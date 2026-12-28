import hashlib
import socket
import ssl
import threading
from datetime import datetime, timedelta, timezone
from unittest.mock import MagicMock, patch

from django.contrib.auth import get_user_model
from django.db import DatabaseError, connections
from django.test import SimpleTestCase, TestCase, TransactionTestCase, override_settings

from certificates import services
from certificates.models import Certificate, CertificateCheck, CertificateStatus, CheckStatus
from domains.models import Domain


def dns_address(address, family=socket.AF_INET):
    endpoint = (address, 443) if family == socket.AF_INET else (address, 443, 0, 0)
    return family, socket.SOCK_STREAM, socket.IPPROTO_TCP, "", endpoint


def certificate_response():
    return {
        "subject": ((("commonName", "ejemplo.com"),),),
        "issuer": ((("organizationName", "Emisor"),), (("commonName", "CA"),)),
        "notBefore": "Jan  1 00:00:00 2026 GMT",
        "notAfter": "Jan  1 00:00:00 2030 GMT",
    }


class AddressTests(SimpleTestCase):
    def test_normalizes_public_ipv4_mapped_ipv6(self):
        answers = [dns_address("::ffff:8.8.8.8", socket.AF_INET6)]
        with patch.object(services.socket, "getaddrinfo", return_value=answers):
            result = services._resolve_addresses("ejemplo.com")
        self.assertEqual(result, [(socket.AF_INET, "8.8.8.8")])

    def test_deduplicates_mapped_address_before_ipv4(self):
        answers = [
            dns_address("::ffff:8.8.8.8", socket.AF_INET6),
            dns_address("8.8.8.8"),
        ]
        with patch.object(services.socket, "getaddrinfo", return_value=answers):
            result = services._resolve_addresses("ejemplo.com")
        self.assertEqual(result, [(socket.AF_INET, "8.8.8.8")])

    def test_rejects_mapped_loopback_without_connecting(self):
        answers = [dns_address("::ffff:127.0.0.1", socket.AF_INET6)]
        with patch.object(services.socket, "getaddrinfo", return_value=answers):
            with patch.object(services.socket, "socket") as connect:
                with self.assertRaises(services._CheckError):
                    services._resolve_addresses("ejemplo.com")
                connect.assert_not_called()

    def test_allowed_addresses_and_deduplication(self):
        answers = [
            dns_address("8.8.8.8"),
            dns_address("8.8.8.8"),
            dns_address("::ffff:8.8.8.8", socket.AF_INET6),
            dns_address("2606:4700:4700::1111", socket.AF_INET6),
        ]
        with patch.object(services.socket, "getaddrinfo", return_value=answers) as resolver:
            result = services._resolve_addresses("ejemplo.com")
        self.assertEqual(result, [
            (socket.AF_INET, "8.8.8.8"),
            (socket.AF_INET6, "2606:4700:4700::1111"),
        ])
        resolver.assert_called_once_with(
            "ejemplo.com", 443, family=socket.AF_UNSPEC,
            type=socket.SOCK_STREAM, proto=socket.IPPROTO_TCP,
        )

    def test_rejects_non_public_addresses_before_any_connection(self):
        addresses = [
            ("10.0.0.1", socket.AF_INET),
            ("127.0.0.1", socket.AF_INET),
            ("169.254.1.1", socket.AF_INET),
            ("240.0.0.1", socket.AF_INET),
            ("224.0.0.1", socket.AF_INET),
            ("0.0.0.0", socket.AF_INET),
            ("100.64.0.1", socket.AF_INET),
            ("::1", socket.AF_INET6),
            ("fe80::1", socket.AF_INET6),
            ("fec0::1", socket.AF_INET6),
            ("ff02::1", socket.AF_INET6),
            ("::", socket.AF_INET6),
            ("::ffff:127.0.0.1", socket.AF_INET6),
        ]
        for address, family in addresses:
            with self.subTest(address=address):
                answers = [dns_address("8.8.8.8"), dns_address(address, family)]
                with patch.object(services.socket, "getaddrinfo", return_value=answers):
                    with patch.object(services.socket, "socket") as connect:
                        with self.assertRaises(services._CheckError):
                            services._resolve_addresses("ejemplo.com")
                        connect.assert_not_called()

    def test_rejects_unparseable_address(self):
        with patch.object(services.socket, "getaddrinfo", return_value=[dns_address("invalida")]):
            with self.assertRaises(services._CheckError):
                services._resolve_addresses("ejemplo.com")

    def test_classification_boundaries(self):
        now = datetime(2026, 12, 23, tzinfo=timezone.utc)
        for remaining, expected in (
            (timedelta(days=30, microseconds=1), CertificateStatus.VALID),
            (timedelta(days=30), CertificateStatus.EXPIRING),
            (timedelta(microseconds=1), CertificateStatus.EXPIRING),
            (timedelta(0), CertificateStatus.EXPIRED),
            (timedelta(microseconds=-1), CertificateStatus.EXPIRED),
        ):
            with self.subTest(remaining=remaining):
                self.assertEqual(services._classify_certificate(now + remaining, now), expected)

    def test_extracts_data_and_sha256(self):
        tls = MagicMock()
        tls.getpeercert.side_effect = [certificate_response(), b"certificado-der"]

        data = services._extract_certificate(tls)

        self.assertEqual(data["common_name"], "ejemplo.com")
        self.assertEqual(data["issuer"], "organizationName=Emisor, commonName=CA")
        self.assertEqual(data["valid_from"], datetime(2026, 1, 1, tzinfo=timezone.utc))
        self.assertEqual(data["valid_until"], datetime(2030, 1, 1, tzinfo=timezone.utc))
        self.assertEqual(data["fingerprint"], hashlib.sha256(b"certificado-der").hexdigest())
        self.assertEqual(tls.getpeercert.call_count, 2)

    def test_rejects_missing_or_oversized_certificate_data(self):
        invalid = []
        missing_name = certificate_response()
        missing_name["subject"] = ()
        invalid.append(missing_name)
        long_issuer = certificate_response()
        long_issuer["issuer"] = ((("commonName", "a" * 513),),)
        invalid.append(long_issuer)
        missing_date = certificate_response()
        del missing_date["notAfter"]
        invalid.append(missing_date)
        missing_issuer_value = certificate_response()
        missing_issuer_value["issuer"] = ((("commonName", None),),)
        invalid.append(missing_issuer_value)
        long_name = certificate_response()
        long_name["subject"] = ((("commonName", "a" * 254),),)
        invalid.append(long_name)
        for response in invalid:
            with self.subTest(response=response):
                tls = MagicMock()
                tls.getpeercert.side_effect = [response, b"certificado-der"]
                with self.assertRaises(services._CheckError):
                    services._extract_certificate(tls)


# Estas pruebas no comprueban el limitador (tiene su propio módulo de pruebas), por lo que
# se anula el intervalo únicamente en esta clase para poder repetir comprobaciones.
@override_settings(CERTIFICATE_CHECK_MIN_INTERVAL_SECONDS=0)
class CheckDomainTests(TestCase):
    def setUp(self):
        user = get_user_model().objects.create_user(username="usuario")
        self.domain = Domain.objects.create(user=user, hostname="ejemplo.com")
        self.resolver = patch.object(
            services.socket, "getaddrinfo", return_value=[dns_address("8.8.8.8")]
        )
        self.socket_factory = patch.object(services.socket, "socket")
        self.context_factory = patch.object(services.ssl, "create_default_context")
        self.dns = self.resolver.start()
        self.sockets = self.socket_factory.start()
        self.contexts = self.context_factory.start()
        self.addCleanup(self.resolver.stop)
        self.addCleanup(self.socket_factory.stop)
        self.addCleanup(self.context_factory.stop)
        self.connection = self.sockets.return_value
        self.tls = self.contexts.return_value.wrap_socket.return_value.__enter__.return_value
        self.tls.getpeercert.side_effect = [certificate_response(), b"certificado-der"]

    def existing_certificate(self):
        return Certificate.objects.create(
            domain=self.domain, common_name="anterior.example", issuer="Emisor anterior",
            valid_from=datetime(2026, 1, 1, tzinfo=timezone.utc),
            valid_until=datetime(2029, 1, 1, tzinfo=timezone.utc),
            fingerprint="a" * 64, status=CertificateStatus.VALID,
        )

    def test_rejects_unsaved_domain_without_history_or_dns(self):
        with self.assertRaises(ValueError):
            services.check_domain(Domain(hostname="ejemplo.com"))
        self.dns.assert_not_called()
        self.assertEqual(CertificateCheck.objects.count(), 0)

    def test_rejects_unsaved_changes_before_dns(self):
        self.domain.hostname = "otro.example"
        check = services.check_domain(self.domain)
        self.assertEqual(check.status, CheckStatus.CHECK_ERROR)
        self.dns.assert_not_called()
        self.sockets.assert_not_called()

    def test_rejects_port_and_invalid_hostname_before_dns(self):
        for field, value in (("port", 8443), ("hostname", "nombre no válido")):
            with self.subTest(field=field):
                Domain.objects.filter(pk=self.domain.pk).update(**{field: value})
                self.domain.refresh_from_db()
                check = services.check_domain(self.domain)
                self.assertEqual(check.status, CheckStatus.CHECK_ERROR)
                self.assertIsNone(check.certificate_status)
                self.dns.assert_not_called()
                Domain.objects.filter(pk=self.domain.pk).update(port=443, hostname="ejemplo.com")
                self.domain.refresh_from_db()

    def test_dns_errors_and_no_results_create_connection_error(self):
        for response in ([], socket.gaierror("fallo")):
            with self.subTest(response=response):
                self.dns.side_effect = response if isinstance(response, Exception) else None
                self.dns.return_value = response
                check = services.check_domain(self.domain)
                self.assertEqual(check.status, CheckStatus.CONNECTION_ERROR)
                self.assertIsNone(check.certificate_status)
                self.sockets.assert_not_called()
        self.assertEqual(CertificateCheck.objects.count(), 2)

    def test_success_connects_to_numeric_ip_and_sends_hostname(self):
        old = self.existing_certificate()
        check = services.check_domain(self.domain)
        old.refresh_from_db()

        self.sockets.assert_called_once_with(socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP)
        self.contexts.assert_called_once_with()
        self.connection.settimeout.assert_called_once_with(services.CONNECTION_TIMEOUT)
        self.connection.connect.assert_called_once_with(("8.8.8.8", 443))
        self.contexts.return_value.wrap_socket.assert_called_once_with(
            self.connection, server_hostname="ejemplo.com"
        )
        self.assertEqual(check.status, CheckStatus.SUCCESS)
        self.assertEqual(check.certificate_status, CertificateStatus.VALID)
        self.assertEqual(old.fingerprint, hashlib.sha256(b"certificado-der").hexdigest())
        self.assertEqual(check.fingerprint, old.fingerprint)
        self.assertEqual(CertificateCheck.objects.count(), 1)
        self.dns.assert_called_once()

    def test_first_success_creates_current_certificate(self):
        check = services.check_domain(self.domain)
        certificate = Certificate.objects.get(domain=self.domain)
        self.assertEqual(check.status, CheckStatus.SUCCESS)
        self.assertEqual(certificate.fingerprint, check.fingerprint)
        self.assertEqual(certificate.common_name, "ejemplo.com")

    def test_forbidden_dns_response_creates_one_error_without_connection(self):
        self.existing_certificate()
        self.dns.return_value = [dns_address("8.8.8.8"), dns_address("10.0.0.1")]
        check = services.check_domain(self.domain)
        self.assertEqual(check.status, CheckStatus.CHECK_ERROR)
        self.assertIsNone(check.certificate_status)
        self.sockets.assert_not_called()
        self.assertEqual(Certificate.objects.get(domain=self.domain).fingerprint, "a" * 64)
        self.assertEqual(CertificateCheck.objects.count(), 1)

    def test_ipv6_connects_directly(self):
        self.dns.return_value = [dns_address("2606:4700:4700::1111", socket.AF_INET6)]
        check = services.check_domain(self.domain)
        self.assertEqual(check.status, CheckStatus.SUCCESS)
        self.sockets.assert_called_once_with(socket.AF_INET6, socket.SOCK_STREAM, socket.IPPROTO_TCP)
        self.connection.connect.assert_called_once_with(("2606:4700:4700::1111", 443, 0, 0))

    def test_ipv4_mapped_ipv6_connects_using_ipv4_and_original_hostname(self):
        self.dns.return_value = [dns_address("::ffff:8.8.8.8", socket.AF_INET6)]
        check = services.check_domain(self.domain)
        self.assertEqual(check.status, CheckStatus.SUCCESS)
        self.sockets.assert_called_once_with(socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP)
        self.connection.connect.assert_called_once_with(("8.8.8.8", 443))
        self.contexts.return_value.wrap_socket.assert_called_once_with(
            self.connection, server_hostname="ejemplo.com"
        )

    def test_timeout_tries_next_address_and_all_failures_keep_certificate(self):
        old = self.existing_certificate()
        self.dns.return_value = [dns_address("8.8.8.8"), dns_address("1.1.1.1")]
        self.connection.connect.side_effect = [TimeoutError(), OSError()]
        check = services.check_domain(self.domain)
        old.refresh_from_db()
        self.assertEqual(check.status, CheckStatus.CONNECTION_ERROR)
        self.assertIsNone(check.certificate_status)
        self.assertEqual(self.connection.connect.call_count, 2)
        self.assertEqual(old.fingerprint, "a" * 64)
        self.contexts.return_value.wrap_socket.assert_not_called()

    def test_connection_error_continues_to_next_address(self):
        self.dns.return_value = [dns_address("8.8.8.8"), dns_address("1.1.1.1")]
        self.connection.connect.side_effect = [TimeoutError(), None]
        check = services.check_domain(self.domain)
        self.assertEqual(check.status, CheckStatus.SUCCESS)
        self.assertEqual(self.connection.connect.call_count, 2)
        self.connection.connect.assert_called_with(("1.1.1.1", 443))

    def test_validation_error_stops_retries_and_preserves_certificate(self):
        old = self.existing_certificate()
        self.dns.return_value = [dns_address("8.8.8.8"), dns_address("1.1.1.1")]
        error = ssl.SSLCertVerificationError()
        error.verify_code = 62
        self.contexts.return_value.wrap_socket.side_effect = error

        check = services.check_domain(self.domain)

        old.refresh_from_db()
        self.assertEqual(check.status, CheckStatus.VALIDATION_ERROR)
        self.assertEqual(check.certificate_status, CertificateStatus.INVALID)
        self.assertEqual(self.connection.connect.call_count, 1)
        self.assertEqual(old.fingerprint, "a" * 64)

    def test_expired_chain_does_not_assert_leaf_expired(self):
        old = self.existing_certificate()
        error = ssl.SSLCertVerificationError()
        error.verify_code = services.CERT_HAS_EXPIRED
        self.contexts.return_value.wrap_socket.side_effect = error
        check = services.check_domain(self.domain)
        old.refresh_from_db()
        self.assertEqual(check.status, CheckStatus.CHECK_ERROR)
        self.assertIsNone(check.certificate_status)
        self.assertEqual(old.fingerprint, "a" * 64)

    def test_tls_handshake_timeout_is_check_error(self):
        old = self.existing_certificate()
        self.contexts.return_value.wrap_socket.side_effect = TimeoutError()
        check = services.check_domain(self.domain)
        old.refresh_from_db()
        self.assertEqual(check.status, CheckStatus.CHECK_ERROR)
        self.assertIsNone(check.certificate_status)
        self.assertEqual(old.fingerprint, "a" * 64)

    def test_unrepresentable_certificate_does_not_replace_current(self):
        old = self.existing_certificate()
        response = certificate_response()
        response["subject"] = ()
        self.tls.getpeercert.side_effect = [response, b"certificado-der"]
        check = services.check_domain(self.domain)
        old.refresh_from_db()
        self.assertEqual(check.status, CheckStatus.CHECK_ERROR)
        self.assertEqual(old.fingerprint, "a" * 64)

    def test_database_failure_is_propagated(self):
        with patch("django.db.models.query.QuerySet.update_or_create", side_effect=DatabaseError("fallo")):
            with self.assertRaises(DatabaseError):
                services.check_domain(self.domain)
        self.assertEqual(CertificateCheck.objects.count(), 0)
        self.assertEqual(Certificate.objects.count(), 0)

    def test_domain_change_during_network_does_not_update_certificate(self):
        old = self.existing_certificate()
        data = {
            "common_name": "ejemplo.com", "issuer": "Emisor",
            "valid_from": datetime(2026, 1, 1, tzinfo=timezone.utc),
            "valid_until": datetime(2030, 1, 1, tzinfo=timezone.utc),
            "fingerprint": "b" * 64,
        }

        def change_domain(hostname, addresses):
            Domain.objects.filter(pk=self.domain.pk).update(hostname="otro.example")
            return data

        with patch.object(services, "_check_tls", side_effect=change_domain):
            check = services.check_domain(self.domain)
        old.refresh_from_db()
        self.assertEqual(check.status, CheckStatus.CHECK_ERROR)
        self.assertIsNone(check.certificate_status)
        self.assertEqual(old.fingerprint, "a" * 64)

    def test_older_check_cannot_overwrite_newer_success(self):
        now = services._now()
        older = now - timedelta(seconds=2)
        newer = now - timedelta(seconds=1)
        data = {
            "common_name": "ejemplo.com", "issuer": "Emisor",
            "valid_from": now, "valid_until": now + timedelta(days=90),
            "fingerprint": "b" * 64,
        }
        with patch.object(services, "_now", side_effect=[older, newer, now, now]):
            with patch.object(services, "_check_tls") as check_tls:
                def complete_out_of_order(hostname, addresses):
                    check_tls.side_effect = None
                    check_tls.return_value = data
                    services.check_domain(self.domain)
                    return {**data, "fingerprint": "a" * 64}

                check_tls.side_effect = complete_out_of_order
                services.check_domain(self.domain)

        self.assertEqual(Certificate.objects.get(domain=self.domain).fingerprint, "b" * 64)
        self.assertEqual(CertificateCheck.objects.filter(domain=self.domain).count(), 2)
        self.assertEqual(
            list(self.domain.certificate_checks.values_list("checked_at", flat=True)),
            [newer, older],
        )

    def test_newer_started_check_can_replace_older_completed_check(self):
        now = services._now()
        older = now - timedelta(seconds=2)
        newer = now - timedelta(seconds=1)
        data = {
            "common_name": "ejemplo.com", "issuer": "Emisor",
            "valid_from": now, "valid_until": now + timedelta(days=90),
            "fingerprint": "a" * 64,
        }
        for start, fingerprint in ((older, "a" * 64), (newer, "b" * 64)):
            services._persist_result(
                self.domain, self.domain._state.db, self.domain.hostname, 443, start,
                CheckStatus.SUCCESS, CertificateStatus.VALID, None,
                {**data, "fingerprint": fingerprint},
            )
        self.assertEqual(Certificate.objects.get(domain=self.domain).fingerprint, "b" * 64)

    def test_equal_start_time_preserves_first_persisted_certificate(self):
        started_at = services._now()
        data = {
            "common_name": "ejemplo.com", "issuer": "Emisor",
            "valid_from": started_at, "valid_until": started_at + timedelta(days=90),
        }
        for fingerprint in ("a" * 64, "b" * 64):
            services._persist_result(
                self.domain, self.domain._state.db, self.domain.hostname, 443, started_at,
                CheckStatus.SUCCESS, CertificateStatus.VALID, None,
                {**data, "fingerprint": fingerprint},
            )
        self.assertEqual(Certificate.objects.get(domain=self.domain).fingerprint, "a" * 64)
        self.assertEqual(
            list(self.domain.certificate_checks.values_list("fingerprint", flat=True)),
            ["b" * 64, "a" * 64],
        )

    def test_equal_timestamp_preserves_certificate_without_success_history(self):
        certificate = self.existing_certificate()
        started_at = services._now()
        Certificate.objects.filter(pk=certificate.pk).update(last_updated=started_at)
        data = {
            "common_name": "ejemplo.com", "issuer": "Emisor",
            "valid_from": started_at, "valid_until": started_at + timedelta(days=90),
            "fingerprint": "b" * 64,
        }
        services._persist_result(
            self.domain, self.domain._state.db, self.domain.hostname, 443, started_at,
            CheckStatus.SUCCESS, CertificateStatus.VALID, None, data,
        )
        certificate.refresh_from_db()
        self.assertEqual(certificate.fingerprint, "a" * 64)
        self.assertEqual(self.domain.certificate_checks.count(), 1)


@override_settings(CERTIFICATE_CHECK_MIN_INTERVAL_SECONDS=0)
class ConcurrentCheckTests(TransactionTestCase):
    def test_older_network_result_cannot_replace_newer_result(self):
        user = get_user_model().objects.create_user(username="usuario")
        domain = Domain.objects.create(user=user, hostname="ejemplo.com")
        older_waiting = threading.Event()
        release_older = threading.Event()
        errors = []
        now = services._now()
        data = {
            "common_name": "ejemplo.com", "issuer": "Emisor",
            "valid_from": now, "valid_until": now + timedelta(days=90),
        }

        def fake_tls(hostname, addresses):
            if threading.current_thread().name == "comprobacion-antigua":
                older_waiting.set()
                if not release_older.wait(10):
                    raise TimeoutError("La prueba de concurrencia no se completó.")
                return {**data, "fingerprint": "a" * 64}
            return {**data, "fingerprint": "b" * 64}

        def run_check():
            try:
                services.check_domain(domain)
            except Exception as exc:
                errors.append(exc)
            finally:
                connections.close_all()

        older = threading.Thread(target=run_check, name="comprobacion-antigua")
        newer = threading.Thread(target=run_check, name="comprobacion-reciente")
        with patch.object(services, "_resolve_addresses", return_value=[]):
            with patch.object(services, "_check_tls", side_effect=fake_tls):
                older.start()
                try:
                    self.assertTrue(older_waiting.wait(10))
                    newer.start()
                    newer.join(10)
                    self.assertFalse(newer.is_alive())
                finally:
                    release_older.set()
                    older.join(10)

        self.assertFalse(older.is_alive())
        self.assertEqual(errors, [])
        self.assertEqual(Certificate.objects.get(domain=domain).fingerprint, "b" * 64)
        self.assertEqual(CertificateCheck.objects.filter(domain=domain).count(), 2)
