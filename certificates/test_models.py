from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError, models, transaction
from django.test import SimpleTestCase, TestCase
from django.utils import timezone

from certificates.models import Certificate, CertificateCheck
from domains.models import Domain


class CertificateFieldTests(SimpleTestCase):
    def test_certificate_and_check_states(self):
        certificate_states = {"valid", "expiring", "expired", "invalid", "unknown"}
        check_states = {"success", "connection_error", "validation_error", "check_error"}

        self.assertEqual(
            {value for value, label in Certificate._meta.get_field("status").choices},
            certificate_states,
        )
        self.assertEqual(
            {value for value, label in CertificateCheck._meta.get_field("certificate_status").choices},
            certificate_states,
        )
        self.assertEqual(
            {value for value, label in CertificateCheck._meta.get_field("status").choices},
            check_states,
        )
        self.assertEqual(Certificate._meta.get_field("status").default, "unknown")

    def test_invalid_states_fail_field_validation(self):
        for model, field_name in (
            (Certificate, "status"),
            (CertificateCheck, "status"),
            (CertificateCheck, "certificate_status"),
        ):
            with self.subTest(model=model.__name__, field=field_name):
                with self.assertRaises(ValidationError):
                    model._meta.get_field(field_name).clean("incorrecto", None)

    def test_field_configuration(self):
        for model in (Certificate, CertificateCheck):
            with self.subTest(model=model.__name__):
                self.assertIsInstance(model._meta.pk, models.BigAutoField)
                for name, length in (
                    ("common_name", 253),
                    ("issuer", 512),
                    ("fingerprint", 64),
                ):
                    self.assertEqual(model._meta.get_field(name).max_length, length)

        self.assertEqual(Certificate._meta.get_field("status").max_length, 10)
        self.assertEqual(CertificateCheck._meta.get_field("status").max_length, 20)
        self.assertEqual(CertificateCheck._meta.get_field("certificate_status").max_length, 10)
        self.assertTrue(Certificate._meta.get_field("last_updated").auto_now)
        self.assertTrue(CertificateCheck._meta.get_field("checked_at").auto_now_add)

        for name in (
            "certificate_status", "common_name", "issuer", "valid_from",
            "valid_until", "fingerprint", "error_message",
        ):
            with self.subTest(field=name):
                field = CertificateCheck._meta.get_field(name)
                self.assertTrue(field.null)
                self.assertTrue(field.blank)

        for name in ("common_name", "issuer", "valid_from", "valid_until", "fingerprint", "status"):
            with self.subTest(field=name):
                field = Certificate._meta.get_field(name)
                self.assertFalse(field.null)
                self.assertFalse(field.blank)

        self.assertEqual(CertificateCheck._meta.ordering, ["-checked_at", "-id"])
        self.assertIsInstance(Certificate._meta.get_field("domain"), models.OneToOneField)
        self.assertIsInstance(CertificateCheck._meta.get_field("domain"), models.ForeignKey)
        self.assertNotIsInstance(
            CertificateCheck._meta.get_field("domain"), models.OneToOneField
        )
        for model, related_name in (
            (Certificate, "certificate"),
            (CertificateCheck, "certificate_checks"),
        ):
            with self.subTest(model=model.__name__):
                field = model._meta.get_field("domain")
                self.assertIs(field.related_model, Domain)
                self.assertIs(field.remote_field.on_delete, models.CASCADE)
                self.assertEqual(field.remote_field.related_name, related_name)


class CertificateModelTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="usuario")
        self.domain = Domain.objects.create(user=self.user, hostname="ejemplo.com")
        now = timezone.now()
        self.certificate_data = {
            "common_name": "ejemplo.com",
            "issuer": "Emisor de ejemplo",
            "valid_from": now,
            "valid_until": now + timedelta(days=90),
            "fingerprint": "a" * 64,
        }

    def test_certificate_creation_and_one_to_one_relation(self):
        certificate = Certificate.objects.create(domain=self.domain, **self.certificate_data)

        self.assertEqual(certificate.domain, self.domain)
        self.assertEqual(self.domain.certificate, certificate)
        self.assertEqual(certificate.status, "unknown")
        self.assertIsNotNone(certificate.last_updated)
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Certificate.objects.create(domain=self.domain, **self.certificate_data)

    def test_domain_can_exist_without_certificate(self):
        self.assertFalse(Certificate.objects.filter(domain=self.domain).exists())
        with self.assertRaises(Certificate.DoesNotExist):
            self.domain.certificate

    def test_checks_are_independent_of_current_certificate(self):
        certificate = Certificate.objects.create(domain=self.domain, **self.certificate_data)
        first = CertificateCheck.objects.create(
            domain=self.domain, status="success", certificate_status="valid",
            **self.certificate_data,
        )
        second = CertificateCheck.objects.create(
            domain=self.domain, status="connection_error", error_message="Error de conexión"
        )
        certificate.refresh_from_db()
        self.assertEqual(certificate.fingerprint, "a" * 64)
        certificate.fingerprint = "b" * 64
        certificate.save()

        first.refresh_from_db()
        second.refresh_from_db()
        self.assertEqual(first.domain, self.domain)
        self.assertEqual(second.domain, self.domain)
        self.assertEqual(first.fingerprint, "a" * 64)
        self.assertEqual(second.error_message, "Error de conexión")
        self.assertEqual(self.domain.certificate_checks.count(), 2)
        for name in (
            "certificate_status", "common_name", "issuer", "valid_from",
            "valid_until", "fingerprint",
        ):
            with self.subTest(field=name):
                self.assertIsNone(getattr(second, name))
        certificate.delete()
        self.assertEqual(self.domain.certificate_checks.count(), 2)

    def test_history_orders_by_date_then_identifier(self):
        first = CertificateCheck.objects.create(domain=self.domain, status="success")
        second = CertificateCheck.objects.create(domain=self.domain, status="check_error")
        latest = CertificateCheck.objects.create(domain=self.domain, status="validation_error")
        timestamp = timezone.now()
        CertificateCheck.objects.filter(pk__in=[first.pk, second.pk]).update(
            checked_at=timestamp
        )
        CertificateCheck.objects.filter(pk=latest.pk).update(
            checked_at=timestamp + timedelta(seconds=1)
        )

        self.assertEqual(
            list(self.domain.certificate_checks.values_list("pk", flat=True)),
            [latest.pk, second.pk, first.pk],
        )

    def test_deleting_domain_removes_certificate_and_checks(self):
        certificate = Certificate.objects.create(domain=self.domain, **self.certificate_data)
        check = CertificateCheck.objects.create(domain=self.domain, status="check_error")

        self.domain.delete()

        self.assertFalse(Certificate.objects.filter(pk=certificate.pk).exists())
        self.assertFalse(CertificateCheck.objects.filter(pk=check.pk).exists())
