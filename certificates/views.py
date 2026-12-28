from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.views.generic import DetailView

from certificates.models import Certificate, CheckStatus
from certificates.services import CheckRateLimitError, check_domain
from domains.models import Domain


class ManualCertificateCheckView(LoginRequiredMixin, View):
    """Inicia una comprobación TLS manual de un dominio del usuario (solo POST)."""

    http_method_names = ["post", "options"]

    def post(self, request, domain_pk):
        domain = get_object_or_404(Domain, pk=domain_pk, user=request.user)
        try:
            check = check_domain(domain)
        except CheckRateLimitError as error:
            messages.warning(
                request,
                "Se ha comprobado este dominio hace muy poco. "
                f"Podrá volver a comprobarlo en {error.retry_after_seconds} segundos.",
            )
        else:
            if check.status == CheckStatus.SUCCESS:
                messages.success(request, "La comprobación del certificado se completó correctamente.")
            else:
                messages.error(
                    request,
                    "La comprobación terminó con errores: "
                    f"{check.get_status_display()}. {check.error_message or ''}".strip(),
                )
        return redirect("certificates:history", domain_pk=domain.pk)


class CertificateHistoryView(LoginRequiredMixin, DetailView):
    """Muestra el certificado actual conocido y el historial de comprobaciones."""

    template_name = "certificates/certificate_history.html"
    context_object_name = "domain"
    pk_url_kwarg = "domain_pk"

    def get_queryset(self):
        return Domain.objects.filter(user=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["certificate"] = Certificate.objects.filter(domain=self.object).first()
        context["checks"] = self.object.certificate_checks.all()
        return context
