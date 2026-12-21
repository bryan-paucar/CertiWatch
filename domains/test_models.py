from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import TestCase

from domains.models import Domain


class DomainModelTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="usuario")

    def test_creation_uses_default_port_and_active_state(self):
        domain = Domain.objects.create(user=self.user, hostname="ejemplo.com")

        self.assertEqual(domain.port, 443)
        self.assertTrue(domain.is_active)

    def test_hostname_is_normalized_to_lowercase(self):
        domain = Domain.objects.create(user=self.user, hostname="Ejemplo.COM")
        domain.refresh_from_db()

        self.assertEqual(domain.hostname, "ejemplo.com")

    def test_full_clean_rejects_invalid_hostname(self):
        domain = Domain(user=self.user, hostname="nombre no válido.example")

        with self.assertRaises(ValidationError):
            domain.full_clean()

    def test_full_clean_accepts_port_range_boundaries(self):
        for port in (1, 65535):
            with self.subTest(port=port):
                domain = Domain(
                    user=self.user,
                    hostname=f"puerto-{port}.example.com",
                    port=port,
                )
                domain.full_clean()

    def test_full_clean_rejects_ports_outside_range(self):
        for port in (0, 65536):
            with self.subTest(port=port):
                domain = Domain(
                    user=self.user,
                    hostname=f"puerto-{port}.example.com",
                    port=port,
                )
                with self.assertRaises(ValidationError):
                    domain.full_clean()

    def test_database_constraint_rejects_duplicate_user_hostname_and_port(self):
        Domain.objects.create(
            user=self.user,
            hostname="ejemplo.com",
            port=443,
        )

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Domain.objects.create(
                    user=self.user,
                    hostname="ejemplo.com",
                    port=443,
                )

    def test_hostname_normalization_prevents_case_variant_duplicates(self):
        Domain.objects.create(
            user=self.user,
            hostname="ejemplo.com",
            port=443,
        )
        duplicate = Domain(
            user=self.user,
            hostname="EjEmPlO.CoM",
            port=443,
        )

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                duplicate.save()

        self.assertEqual(duplicate.hostname, "ejemplo.com")

    def test_same_hostname_and_port_are_allowed_for_different_users(self):
        other_user = get_user_model().objects.create_user(username="otro-usuario")
        first_domain = Domain.objects.create(
            user=self.user,
            hostname="ejemplo.com",
            port=443,
        )
        second_domain = Domain.objects.create(
            user=other_user,
            hostname="ejemplo.com",
            port=443,
        )

        self.assertNotEqual(first_domain.user_id, second_domain.user_id)

    def test_string_representation_includes_hostname_and_port(self):
        domain = Domain.objects.create(
            user=self.user,
            hostname="ejemplo.com",
            port=8443,
        )

        self.assertEqual(str(domain), "ejemplo.com:8443")
