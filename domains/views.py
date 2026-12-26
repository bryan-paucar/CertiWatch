from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import ValidationError
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from domains.forms import DomainForm
from domains.models import Domain


class UserDomainQuerySetMixin(LoginRequiredMixin):
    model = Domain

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)


class DomainListView(UserDomainQuerySetMixin, ListView):
    template_name = "domains/domain_list.html"
    context_object_name = "domains"

    def get_queryset(self):
        queryset = super().get_queryset().order_by("hostname", "port")
        hostname = self.request.GET.get("hostname", "").strip()
        if hostname:
            queryset = queryset.filter(hostname__icontains=hostname)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["search_hostname"] = self.request.GET.get("hostname", "").strip()
        return context


class DomainFormViewMixin:
    form_class = DomainForm

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def form_valid(self, form):
        self.object = form.save(commit=False)
        self.object.user = self.request.user
        try:
            self.object.full_clean()
        except ValidationError as error:
            form.add_error(None, error)
            return self.form_invalid(form)

        messages.success(self.request, self.success_message)
        return super().form_valid(form)


class DomainCreateView(LoginRequiredMixin, DomainFormViewMixin, CreateView):
    model = Domain
    template_name = "domains/domain_form.html"
    success_message = "El dominio se registró correctamente."
    success_url = reverse_lazy("domains:list")


class DomainDetailView(UserDomainQuerySetMixin, DetailView):
    template_name = "domains/domain_detail.html"
    context_object_name = "domain"


class DomainUpdateView(UserDomainQuerySetMixin, DomainFormViewMixin, UpdateView):
    template_name = "domains/domain_form.html"
    context_object_name = "domain"
    success_message = "El dominio se actualizó correctamente."

    def get_success_url(self):
        return reverse("domains:detail", kwargs={"pk": self.object.pk})


class DomainDeleteView(UserDomainQuerySetMixin, DeleteView):
    template_name = "domains/domain_confirm_delete.html"
    context_object_name = "domain"
    success_url = reverse_lazy("domains:list")

    def form_valid(self, form):
        messages.success(self.request, "El dominio se eliminó correctamente.")
        return super().form_valid(form)
