from django.db import models


class CertificateStatus(models.TextChoices):
    VALID = "valid", "Válido"
    EXPIRING = "expiring", "Próximo a caducar"
    EXPIRED = "expired", "Caducado"
    INVALID = "invalid", "No válido"
    UNKNOWN = "unknown", "Desconocido"


class CheckStatus(models.TextChoices):
    SUCCESS = "success", "Correcta"
    CONNECTION_ERROR = "connection_error", "Error de conexión"
    VALIDATION_ERROR = "validation_error", "Error de validación"
    CHECK_ERROR = "check_error", "Error de comprobación"


class Certificate(models.Model):
    domain = models.OneToOneField(
        "domains.Domain", on_delete=models.CASCADE, related_name="certificate"
    )
    common_name = models.CharField(max_length=253)
    issuer = models.CharField(max_length=512)
    valid_from = models.DateTimeField()
    valid_until = models.DateTimeField()
    fingerprint = models.CharField(max_length=64)
    status = models.CharField(
        max_length=10, choices=CertificateStatus.choices, default=CertificateStatus.UNKNOWN
    )
    last_updated = models.DateTimeField(auto_now=True)


class CertificateCheck(models.Model):
    domain = models.ForeignKey(
        "domains.Domain", on_delete=models.CASCADE, related_name="certificate_checks"
    )
    checked_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=CheckStatus.choices)
    certificate_status = models.CharField(
        max_length=10, choices=CertificateStatus.choices, null=True, blank=True
    )
    common_name = models.CharField(max_length=253, null=True, blank=True)
    issuer = models.CharField(max_length=512, null=True, blank=True)
    valid_from = models.DateTimeField(null=True, blank=True)
    valid_until = models.DateTimeField(null=True, blank=True)
    fingerprint = models.CharField(max_length=64, null=True, blank=True)
    error_message = models.TextField(null=True, blank=True)

    class Meta:
        ordering = ["-checked_at", "-id"]


class CertificateCheckThrottle(models.Model):
    """Inicio de la última comprobación autorizada de cada dominio."""

    domain = models.OneToOneField(
        "domains.Domain", on_delete=models.CASCADE, related_name="certificate_check_throttle"
    )
    last_started_at = models.DateTimeField(null=True, blank=True)