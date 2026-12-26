import pytest
from django.contrib.auth import get_user_model

from domains.forms import DomainForm
from domains.models import Domain


@pytest.fixture
def user(db):
    return get_user_model().objects.create_user(username="usuario")


@pytest.fixture
def other_user(db):
    return get_user_model().objects.create_user(username="otro-usuario")


def form_data(hostname="ejemplo.com", port=443, is_active=True):
    return {"hostname": hostname, "port": port, "is_active": is_active}


@pytest.mark.django_db
def test_form_rejects_invalid_hostname(user):
    form = DomainForm(form_data("nombre no válido.example"), user=user)

    assert not form.is_valid()
    assert "hostname" in form.errors


@pytest.mark.django_db
def test_form_normalizes_hostname(user):
    form = DomainForm(form_data("EjEmPlO.COM"), user=user)

    assert form.is_valid(), form.errors
    domain = form.save(commit=False)
    assert domain.hostname == "ejemplo.com"


@pytest.mark.django_db
def test_form_rejects_duplicate_hostname_and_port_for_same_user(user):
    Domain.objects.create(user=user, hostname="ejemplo.com", port=443)
    form = DomainForm(form_data("EJEMPLO.com", 443), user=user)

    assert not form.is_valid()
    assert form.non_field_errors()


@pytest.mark.django_db
def test_form_allows_same_hostname_and_port_for_another_user(user, other_user):
    Domain.objects.create(user=user, hostname="ejemplo.com", port=443)
    form = DomainForm(form_data("ejemplo.com", 443), user=other_user)

    assert form.is_valid(), form.errors


@pytest.mark.django_db
def test_form_does_not_expose_owner_field(user):
    form = DomainForm(user=user)

    assert "user" not in form.fields


@pytest.mark.django_db
@pytest.mark.parametrize("port", [0, 65536])
def test_form_rejects_ports_outside_model_range(user, port):
    form = DomainForm(form_data(port=port), user=user)

    assert not form.is_valid()
    assert "port" in form.errors
