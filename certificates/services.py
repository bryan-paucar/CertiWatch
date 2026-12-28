import hashlib
import ipaddress
import logging
import math
import socket
import ssl
from datetime import datetime, timedelta, timezone

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import transaction

from certificates.models import (
    Certificate, CertificateCheck, CertificateCheckThrottle, CertificateStatus, CheckStatus,
)
from domains.models import Domain


logger = logging.getLogger(__name__)
CONNECTION_TIMEOUT = 5
CERT_HAS_EXPIRED = 10


class CheckRateLimitError(Exception):
    """Se ha superado el intervalo mínimo entre comprobaciones de un dominio."""

    def __init__(self, retry_after_seconds):
        super().__init__(
            f"Debe esperar {retry_after_seconds} segundos antes de volver a comprobar el dominio."
        )
        self.retry_after_seconds = retry_after_seconds


class _CheckError(Exception):
    def __init__(self, status, message, certificate_status=None):
        super().__init__(message)
        self.status = status
        self.message = message
        self.certificate_status = certificate_status


def _now():
    return datetime.now(timezone.utc)


def _validate_domain(domain):
    try:
        hostname = Domain._meta.get_field("hostname").clean(domain.hostname, domain)
    except ValidationError as exc:
        raise _CheckError(CheckStatus.CHECK_ERROR, "El nombre del dominio no es válido.") from exc
    if domain.port != 443:
        raise _CheckError(CheckStatus.CHECK_ERROR, "El puerto de comprobación no está permitido.")
    return hostname.lower()


def _allowed_address(address):
    mapped = getattr(address, "ipv4_mapped", None)
    if mapped is not None:
        return _allowed_address(mapped)
    return (
        address.is_global
        and not address.is_private
        and not address.is_loopback
        and not address.is_link_local
        and not address.is_multicast
        and not address.is_reserved
        and not address.is_unspecified
        and not getattr(address, "is_site_local", False)
    )


def _resolve_addresses(hostname):
    try:
        results = socket.getaddrinfo(
            hostname, 443, family=socket.AF_UNSPEC,
            type=socket.SOCK_STREAM, proto=socket.IPPROTO_TCP,
        )
    except OSError as exc:
        raise _CheckError(CheckStatus.CONNECTION_ERROR, "No se pudo resolver el dominio.") from exc
    if not results:
        raise _CheckError(CheckStatus.CONNECTION_ERROR, "No se encontraron direcciones para el dominio.")

    addresses = []
    seen = set()
    for family, socktype, protocol, _, sockaddr in results:
        try:
            if family not in (socket.AF_INET, socket.AF_INET6):
                raise ValueError
            address = ipaddress.ip_address(sockaddr[0])
            if (family == socket.AF_INET and address.version != 4) or (
                family == socket.AF_INET6 and (address.version != 6 or sockaddr[3] != 0)
            ):
                raise ValueError
            mapped = getattr(address, "ipv4_mapped", None)
            if mapped is not None:
                address = mapped
                family = socket.AF_INET
            if not _allowed_address(address):
                raise ValueError
        except (ValueError, IndexError, TypeError) as exc:
            raise _CheckError(
                CheckStatus.CHECK_ERROR, "La resolución contiene una dirección no permitida."
            ) from exc
        if address not in seen:
            seen.add(address)
            addresses.append((family, str(address)))
    return addresses


def _extract_certificate(tls_socket):
    try:
        decoded = tls_socket.getpeercert()
        der = tls_socket.getpeercert(binary_form=True)
        common_names = [
            value
            for rdn in decoded["subject"]
            for name, value in rdn
            if name == "commonName"
        ]
        if not common_names:
            raise ValueError
        issuer_parts = [part for rdn in decoded["issuer"] for part in rdn]
        if not issuer_parts or any(
            not isinstance(name, str) or not name or not isinstance(value, str) or not value
            for name, value in issuer_parts
        ):
            raise ValueError
        issuer = ", ".join(f"{name}={value}" for name, value in issuer_parts)
        common_name = common_names[0]
        if not isinstance(common_name, str) or not common_name or not issuer or not der:
            raise ValueError
        for field_name, value in (("common_name", common_name), ("issuer", issuer)):
            if "\x00" in value:
                raise ValueError
            Certificate._meta.get_field(field_name).clean(value, None)
        valid_from = datetime.fromtimestamp(
            ssl.cert_time_to_seconds(decoded["notBefore"]), tz=timezone.utc
        )
        valid_until = datetime.fromtimestamp(
            ssl.cert_time_to_seconds(decoded["notAfter"]), tz=timezone.utc
        )
        if valid_from > valid_until:
            raise ValueError
        return {
            "common_name": common_name,
            "issuer": issuer,
            "valid_from": valid_from,
            "valid_until": valid_until,
            "fingerprint": hashlib.sha256(der).hexdigest(),
        }
    except (KeyError, TypeError, ValueError, OverflowError, ValidationError) as exc:
        raise _CheckError(
            CheckStatus.CHECK_ERROR, "Los datos del certificado son incompletos o no válidos."
        ) from exc


def _classify_certificate(valid_until, now):
    if now >= valid_until:
        return CertificateStatus.EXPIRED
    if valid_until - now <= timedelta(days=30):
        return CertificateStatus.EXPIRING
    return CertificateStatus.VALID


def _check_tls(hostname, addresses):
    context = ssl.create_default_context()
    for family, address in addresses:
        try:
            connection = socket.socket(family, socket.SOCK_STREAM, socket.IPPROTO_TCP)
        except OSError:
            continue
        with connection:
            connection.settimeout(CONNECTION_TIMEOUT)
            destination = (address, 443) if family == socket.AF_INET else (address, 443, 0, 0)
            try:
                connection.connect(destination)
            except OSError:
                continue
            try:
                with context.wrap_socket(connection, server_hostname=hostname) as tls_socket:
                    return _extract_certificate(tls_socket)
            except ssl.SSLCertVerificationError as exc:
                if exc.verify_code == CERT_HAS_EXPIRED:
                    raise _CheckError(
                        CheckStatus.CHECK_ERROR,
                        "Se ha detectado una caducidad en la cadena de certificados.",
                    ) from exc
                raise _CheckError(
                    CheckStatus.VALIDATION_ERROR,
                    "No se pudo validar el certificado TLS.",
                    CertificateStatus.INVALID,
                ) from exc
            except (ssl.SSLError, OSError) as exc:
                raise _CheckError(
                    CheckStatus.CHECK_ERROR, "No se pudo completar la comprobación TLS."
                ) from exc
    raise _CheckError(CheckStatus.CONNECTION_ERROR, "No se pudo establecer la conexión.")


def _persist_result(domain, database, hostname, port, started_at, status, certificate_status,
                    error_message, certificate_data):
    with transaction.atomic(using=database):
        locked_domain = Domain.objects.using(database).select_for_update().get(pk=domain.pk)
        if locked_domain.hostname.lower() != hostname or locked_domain.port != port:
            status = CheckStatus.CHECK_ERROR
            certificate_status = None
            error_message = "El dominio cambió durante la comprobación."
            certificate_data = None

        checks = CertificateCheck.objects.using(database).filter(
            domain=locked_domain, status=CheckStatus.SUCCESS
        )
        latest_success = checks.order_by("-checked_at", "-id").first()
        certificate = Certificate.objects.using(database).filter(domain=locked_domain).first()

        check = CertificateCheck.objects.using(database).create(
            domain=locked_domain,
            status=status,
            certificate_status=certificate_status,
            error_message=error_message,
            **(certificate_data or {}),
        )
        # auto_now_add registra la inserción; el inicio permite ordenar intentos concurrentes.
        CertificateCheck.objects.using(database).filter(pk=check.pk).update(checked_at=started_at)
        check.checked_at = started_at

        # Ante un empate se conserva el certificado que ya se ha persistido.
        newer = latest_success and latest_success.checked_at >= started_at
        if certificate and not latest_success and certificate.last_updated >= started_at:
            newer = True
        if status == CheckStatus.SUCCESS and not newer:
            Certificate.objects.using(database).update_or_create(
                domain=locked_domain,
                defaults={**certificate_data, "status": certificate_status},
            )
        return check


def _reserve_check(domain, database, started_at):
    """Reserva de forma atómica el inicio de una comprobación del dominio."""
    interval = settings.CERTIFICATE_CHECK_MIN_INTERVAL_SECONDS
    with transaction.atomic(using=database):
        # get_or_create tolera la creación concurrente del primer registro.
        CertificateCheckThrottle.objects.using(database).get_or_create(domain_id=domain.pk)
        throttle = CertificateCheckThrottle.objects.using(database).select_for_update().get(
            domain_id=domain.pk
        )
        if interval > 0 and throttle.last_started_at is not None:
            elapsed = (started_at - throttle.last_started_at).total_seconds()
            remaining = interval - elapsed
            if remaining > 0:
                raise CheckRateLimitError(math.ceil(remaining))
        throttle.last_started_at = started_at
        throttle.save(update_fields=["last_started_at"])


def check_domain(domain: Domain) -> CertificateCheck:
    started_at = _now()
    hostname = domain.hostname.lower() if isinstance(domain, Domain) and isinstance(
        domain.hostname, str
    ) else ""
    port = domain.port if isinstance(domain, Domain) else None
    database, saved_domain = _validate_saved_domain(domain)
    # La reserva se realiza antes de cualquier operación de red.
    _reserve_check(domain, database, started_at)
    try:
        if domain.hostname != saved_domain.hostname or domain.port != saved_domain.port:
            raise _CheckError(CheckStatus.CHECK_ERROR, "El dominio cambió durante la comprobación.")
        hostname = _validate_domain(domain)
        data = _check_tls(hostname, _resolve_addresses(hostname))
        certificate_status = _classify_certificate(data["valid_until"], _now())
        status = CheckStatus.SUCCESS
        message = None
    except _CheckError as exc:
        data = None
        status = exc.status
        certificate_status = exc.certificate_status
        message = exc.message
    except Exception:
        logger.exception("Error inesperado durante la comprobación TLS.")
        data = None
        status = CheckStatus.CHECK_ERROR
        certificate_status = None
        message = "Se produjo un error durante la comprobación."
    return _persist_result(
        domain, database, hostname, port, started_at, status, certificate_status, message, data
    )


def _validate_saved_domain(domain):
    if not isinstance(domain, Domain) or domain.pk is None or domain._state.adding:
        raise ValueError("El dominio debe estar guardado.")
    database = domain._state.db or "default"
    try:
        saved_domain = Domain.objects.using(database).get(pk=domain.pk)
    except Domain.DoesNotExist as exc:
        raise ValueError("El dominio debe estar guardado.") from exc
    return database, saved_domain
