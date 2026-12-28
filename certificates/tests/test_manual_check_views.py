from datetime import datetime, timezone
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.contrib.messages import get_messages
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from certificates import services
from certificates.models import Certificate, CertificateCheck, CertificateStatus, CheckStatus
from certificates.services import CheckRateLimitError
from domains.models import Domain


def certificate_data(fingerprint="b" * 64):
    return {
        "common_name": "ejemplo.com", "issuer": "Emisor",
        "valid_from": datetime(2026, 1, 1, tzinfo=timezone.utc),
        "valid_until": datetime(2030, 1, 1, tzinfo=timezone.utc),
        "fingerprint": fingerprint,
    }


class ViewTestCase(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(username="usuario", password="clave-segura")
        self.other = User.objects.create_user(username="otro", password="clave-segura")
        self.domain = Domain.objects.create(user=self.user, hostname="ejemplo.com")
        self.foreign = Domain.objects.create(user=self.other, hostname="ajeno.example")
        self.client.force_login(self.user)

    def check_url(self, domain):
        return reverse("certificates:check", kwargs={"domain_pk": domain.pk})

    def history_url(self, domain):
        return reverse("certificates:history", kwargs={"domain_pk": domain.pk})


class SecurityTests(ViewTestCase):
    def test_urls_use_expected_prefix(self):
        self.assertEqual(self.check_url(self.domain), f"/certificados/dominios/{self.domain.pk}/comprobar/")
        self.assertEqual(self.history_url(self.domain), f"/certificados/dominios/{self.domain.pk}/historial/")

    def test_anonymous_user_cannot_check_or_view_history(self):
        client = Client()
        with patch("certificates.views.check_domain") as service:
            response = client.post(self.check_url(self.domain))
            service.assert_not_called()
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith("/accounts/login/"))
        response = client.get(self.history_url(self.domain))
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith("/accounts/login/"))

    def test_user_cannot_check_foreign_domain(self):
        with patch("certificates.views.check_domain") as service:
            response = self.client.post(self.check_url(self.foreign))
            service.assert_not_called()
        self.assertEqual(response.status_code, 404)

    def test_user_cannot_view_foreign_history(self):
        response = self.client.get(self.history_url(self.foreign))
        self.assertEqual(response.status_code, 404)

    def test_get_does_not_start_checks(self):
        with patch("certificates.views.check_domain") as service:
            response = self.client.get(self.check_url(self.domain))
            service.assert_not_called()
        self.assertEqual(response.status_code, 405)

    def test_post_requires_csrf_token(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.user)
        with patch("certificates.views.check_domain") as service:
            response = client.post(self.check_url(self.domain))
            service.assert_not_called()
        self.assertEqual(response.status_code, 403)

    def test_detail_form_uses_post_and_csrf(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.user)
        response = client.get(reverse("domains:detail", kwargs={"pk": self.domain.pk}))
        html = response.content.decode()
        self.assertIn('method="post"', html)
        self.assertIn(f'action="{self.check_url(self.domain)}"', html)
        self.assertIn("csrfmiddlewaretoken", html)
        self.assertIn("Comprobar certificado", html)
        self.assertIn(f'href="{self.history_url(self.domain)}"', html)


class ManualCheckTests(ViewTestCase):
    def messages(self, response):
        return [str(message) for message in get_messages(response.wsgi_request)]

    def test_successful_check_calls_central_service_and_redirects(self):
        check = CertificateCheck.objects.create(domain=self.domain, status=CheckStatus.SUCCESS)
        with patch("certificates.views.check_domain", return_value=check) as service:
            response = self.client.post(self.check_url(self.domain))
        service.assert_called_once_with(self.domain)
        self.assertRedirects(response, self.history_url(self.domain))
        self.assertIn("correctamente", self.messages(response)[0])

    def test_failed_check_shows_error_message(self):
        check = CertificateCheck.objects.create(
            domain=self.domain, status=CheckStatus.CONNECTION_ERROR,
            error_message="No se pudo establecer la conexión.",
        )
        with patch("certificates.views.check_domain", return_value=check):
            response = self.client.post(self.check_url(self.domain))
        self.assertRedirects(response, self.history_url(self.domain))
        message = self.messages(response)[0]
        self.assertIn("errores", message)
        self.assertIn("No se pudo establecer la conexión.", message)

    def test_rate_limited_request_shows_remaining_time(self):
        with patch("certificates.views.check_domain", side_effect=CheckRateLimitError(42)):
            response = self.client.post(self.check_url(self.domain))
        self.assertRedirects(response, self.history_url(self.domain))
        self.assertIn("42 segundos", self.messages(response)[0])

    def test_unexpected_exceptions_are_not_hidden(self):
        self.client.raise_request_exception = False
        with patch("certificates.views.check_domain", side_effect=RuntimeError("fallo")):
            response = self.client.post(self.check_url(self.domain))
        self.assertEqual(response.status_code, 500)

    @override_settings(CERTIFICATE_CHECK_MIN_INTERVAL_SECONDS=60)
    def test_second_request_is_limited_without_new_tls_connection(self):
        with patch.object(services, "_resolve_addresses", return_value=["x"]) as resolver:
            with patch.object(services, "_check_tls", return_value=certificate_data()) as tls:
                first = self.client.post(self.check_url(self.domain), follow=True)
                second = self.client.post(self.check_url(self.domain), follow=True)
        self.assertEqual(resolver.call_count, 1)
        self.assertEqual(tls.call_count, 1)
        self.assertEqual(CertificateCheck.objects.filter(domain=self.domain).count(), 1)
        self.assertContains(first, "completó correctamente")
        self.assertContains(second, "segundos")


class HistoryTests(ViewTestCase):
    def test_history_without_certificate_or_checks(self):
        response = self.client.get(self.history_url(self.domain))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Todavía no se ha obtenido información válida")
        self.assertContains(response, "Todavía no se ha realizado ninguna comprobación")

    def test_history_shows_current_certificate_and_checks(self):
        Certificate.objects.create(
            domain=self.domain, status=CertificateStatus.VALID, **certificate_data("a" * 64)
        )
        CertificateCheck.objects.create(
            domain=self.domain, status=CheckStatus.SUCCESS,
            certificate_status=CertificateStatus.VALID, **certificate_data("a" * 64),
        )
        CertificateCheck.objects.create(
            domain=self.domain, status=CheckStatus.CONNECTION_ERROR,
            error_message="No se pudo establecer la conexión.",
        )
        response = self.client.get(self.history_url(self.domain))
        self.assertContains(response, "a" * 64)
        self.assertContains(response, "Emisor")
        self.assertContains(response, "Correcta")
        self.assertContains(response, "Error de conexión")
        self.assertContains(response, "No se pudo establecer la conexión.")
        checks = list(response.context["checks"])
        self.assertEqual(checks, list(self.domain.certificate_checks.all()))

    def test_failed_checks_do_not_overwrite_current_certificate_and_history_is_kept(self):
        with override_settings(CERTIFICATE_CHECK_MIN_INTERVAL_SECONDS=0):
            with patch.object(services, "_resolve_addresses", return_value=["x"]):
                with patch.object(services, "_check_tls", return_value=certificate_data()):
                    self.client.post(self.check_url(self.domain))
                error = services._CheckError(CheckStatus.CONNECTION_ERROR, "Sin conexión.")
                with patch.object(services, "_check_tls", side_effect=error):
                    self.client.post(self.check_url(self.domain))
        certificate = Certificate.objects.get(domain=self.domain)
        self.assertEqual(certificate.fingerprint, "b" * 64)
        statuses = list(self.domain.certificate_checks.values_list("status", flat=True))
        self.assertEqual(sorted(statuses), [CheckStatus.CONNECTION_ERROR, CheckStatus.SUCCESS])
        response = self.client.get(self.history_url(self.domain))
        self.assertEqual(len(response.context["checks"]), 2)
        self.assertEqual(response.context["certificate"].fingerprint, "b" * 64)
