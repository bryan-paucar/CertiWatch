import threading
from datetime import timedelta
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.db import connections
from django.test import TestCase, TransactionTestCase, override_settings

from certificates import services
from certificates.models import CertificateCheck, CertificateCheckThrottle, CheckStatus
from certificates.services import CheckRateLimitError
from domains.models import Domain


def make_domain(hostname="ejemplo.com", username="usuario"):
    user, _ = get_user_model().objects.get_or_create(username=username)
    return Domain.objects.create(user=user, hostname=hostname)


def patch_network():
    """Evita cualquier conexión real: DNS sin resultados genera connection_error."""
    return patch.object(services, "_resolve_addresses", return_value=[])


@override_settings(CERTIFICATE_CHECK_MIN_INTERVAL_SECONDS=60)
class RateLimitTests(TestCase):
    def setUp(self):
        self.domain = make_domain()
        resolver = patch_network()
        self.resolver = resolver.start()
        self.addCleanup(resolver.stop)
        tls = patch.object(services, "_check_tls")
        self.tls = tls.start()
        self.addCleanup(tls.stop)
        self.tls.side_effect = services._CheckError(CheckStatus.CONNECTION_ERROR, "Sin conexión.")

    def test_first_check_is_allowed(self):
        check = services.check_domain(self.domain)
        self.assertEqual(check.status, CheckStatus.CONNECTION_ERROR)
        self.assertEqual(CertificateCheck.objects.count(), 1)
        self.assertIsNotNone(self.domain.certificate_check_throttle.last_started_at)

    def test_second_check_within_interval_is_rejected_without_network_or_history(self):
        services.check_domain(self.domain)
        self.resolver.reset_mock()
        self.tls.reset_mock()

        with self.assertRaises(CheckRateLimitError) as context:
            services.check_domain(self.domain)

        self.assertTrue(0 < context.exception.retry_after_seconds <= 60)
        self.resolver.assert_not_called()
        self.tls.assert_not_called()
        self.assertEqual(CertificateCheck.objects.count(), 1)

    def test_check_is_allowed_after_interval(self):
        services.check_domain(self.domain)
        CertificateCheckThrottle.objects.filter(domain=self.domain).update(
            last_started_at=services._now() - timedelta(seconds=61)
        )
        services.check_domain(self.domain)
        self.assertEqual(CertificateCheck.objects.count(), 2)

    def test_remaining_seconds_are_reported(self):
        start = services._now()
        CertificateCheckThrottle.objects.create(
            domain=self.domain, last_started_at=start - timedelta(seconds=45)
        )
        with patch.object(services, "_now", return_value=start):
            with self.assertRaises(CheckRateLimitError) as context:
                services.check_domain(self.domain)
        self.assertEqual(context.exception.retry_after_seconds, 15)

    def test_domains_have_independent_limits(self):
        other = make_domain("otro.example")
        services.check_domain(self.domain)
        services.check_domain(other)
        with self.assertRaises(CheckRateLimitError):
            services.check_domain(other)
        self.assertEqual(CertificateCheck.objects.count(), 2)

    def test_manual_and_automatic_callers_share_the_same_control(self):
        # Ambos orígenes invocan check_domain(), que contiene el limitador.
        services.check_domain(self.domain)  # origen manual (vista)
        with self.assertRaises(CheckRateLimitError):
            services.check_domain(Domain.objects.get(pk=self.domain.pk))  # tarea automática

    def test_rate_limit_does_not_depend_on_check_status_values(self):
        self.assertEqual(
            set(CheckStatus.values),
            {"success", "connection_error", "validation_error", "check_error"},
        )


class ThrottleModelTests(TestCase):
    def test_creation_and_nullable_field(self):
        domain = make_domain()
        throttle = CertificateCheckThrottle.objects.create(domain=domain)
        self.assertIsNone(throttle.last_started_at)
        self.assertEqual(domain.certificate_check_throttle, throttle)

    def test_deleting_domain_deletes_throttle(self):
        domain = make_domain()
        CertificateCheckThrottle.objects.create(domain=domain, last_started_at=services._now())
        domain.delete()
        self.assertEqual(CertificateCheckThrottle.objects.count(), 0)


@override_settings(CERTIFICATE_CHECK_MIN_INTERVAL_SECONDS=60)
class ConcurrentRateLimitTests(TransactionTestCase):
    def test_concurrent_reservations_allow_only_one_check(self):
        domain = make_domain()
        barrier = threading.Barrier(5)
        results = []
        lock = threading.Lock()

        def attempt():
            try:
                barrier.wait(10)
                services.check_domain(Domain.objects.get(pk=domain.pk))
                outcome = "ok"
            except CheckRateLimitError:
                outcome = "limited"
            except Exception as exc:  # pragma: no cover - se verifica en la aserción
                outcome = repr(exc)
            finally:
                connections.close_all()
            with lock:
                results.append(outcome)

        with patch_network():
            threads = [threading.Thread(target=attempt) for _ in range(5)]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join(30)

        self.assertEqual(sorted(results), ["limited"] * 4 + ["ok"])
        self.assertEqual(CertificateCheck.objects.filter(domain=domain).count(), 1)
