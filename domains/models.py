from django.conf import settings
from django.core.validators import DomainNameValidator, MaxValueValidator, MinValueValidator
from django.db import models


class Domain(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    hostname = models.CharField(max_length=253, validators=[DomainNameValidator()])
    port = models.PositiveIntegerField(
        default=443,
        validators=[MinValueValidator(1), MaxValueValidator(65535)],
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "hostname", "port"],
                name="unique_domain_user_hostname_port",
            ),
        ]

    def clean(self):
        self.normalize_hostname()
        super().clean()

    def normalize_hostname(self):
        if self.hostname:
            self.hostname = self.hostname.lower()

    def save(self, *args, **kwargs):
        self.normalize_hostname()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.hostname}:{self.port}"
