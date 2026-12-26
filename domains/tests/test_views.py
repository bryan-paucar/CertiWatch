import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

from domains.models import Domain


@pytest.fixture
def user(db):
    return get_user_model().objects.create_user(username="usuario", password="clave-segura")


@pytest.fixture
def other_user(db):
    return get_user_model().objects.create_user(
        username="otro-usuario",
        password="clave-segura",
    )


@pytest.fixture
def domain(user):
    return Domain.objects.create(user=user, hostname="ejemplo.com")


@pytest.fixture
def authenticated_client(client, user):
    client.force_login(user)
    return client


@pytest.mark.django_db
@pytest.mark.parametrize(
    "url_name",
    ["domains:list", "domains:create"],
)
def test_private_views_redirect_anonymous_users(client, url_name):
    response = client.get(reverse(url_name))

    assert response.status_code == 302
    assert response.url.startswith("/accounts/login/")


@pytest.mark.django_db
@pytest.mark.parametrize(
    "url_name",
    ["domains:detail", "domains:update", "domains:delete"],
)
def test_object_views_redirect_anonymous_users(client, domain, url_name):
    response = client.get(reverse(url_name, kwargs={"pk": domain.pk}))

    assert response.status_code == 302
    assert response.url.startswith("/accounts/login/")


@pytest.mark.django_db
def test_authenticated_user_can_open_domain_list(authenticated_client):
    response = authenticated_client.get(reverse("domains:list"))

    assert response.status_code == 200


@pytest.mark.django_db
@pytest.mark.parametrize(
    ("url_name", "template_name", "uses_domain"),
    [
        ("domains:create", "domains/domain_form.html", False),
        ("domains:update", "domains/domain_form.html", True),
        ("domains:delete", "domains/domain_confirm_delete.html", True),
        ("domains:detail", "domains/domain_detail.html", True),
        ("domains:list", "domains/domain_list.html", False),
    ],
)
def test_authenticated_get_renders_expected_template(
    authenticated_client, domain, url_name, template_name, uses_domain,
):
    kwargs = {"pk": domain.pk} if uses_domain else {}

    response = authenticated_client.get(reverse(url_name, kwargs=kwargs))

    assert response.status_code == 200
    assert template_name in [template.name for template in response.templates]


@pytest.mark.django_db
def test_create_assigns_request_user_and_ignores_submitted_owner(
    authenticated_client,
    user,
    other_user,
):
    response = authenticated_client.post(
        reverse("domains:create"),
        {
            "hostname": "Ejemplo.COM",
            "port": 443,
            "is_active": True,
            "user": other_user.pk,
        },
    )

    domain = Domain.objects.get(hostname="ejemplo.com", port=443)
    assert response.status_code == 302
    assert domain.user == user
    assert response.url == reverse("domains:list")


@pytest.mark.django_db
def test_list_contains_only_request_users_domains(
    authenticated_client,
    user,
    other_user,
):
    own_domain = Domain.objects.create(user=user, hostname="propio.example")
    foreign_domain = Domain.objects.create(user=other_user, hostname="ajeno.example")

    response = authenticated_client.get(reverse("domains:list"))

    assert response.status_code == 200
    assert list(response.context["domains"]) == [own_domain]
    assert foreign_domain not in response.context["domains"]


@pytest.mark.django_db
def test_list_can_search_by_hostname(authenticated_client, user, other_user):
    matching_domain = Domain.objects.create(user=user, hostname="buscar.example")
    Domain.objects.create(user=user, hostname="otro.example")
    Domain.objects.create(user=other_user, hostname="buscar-ajeno.example")

    response = authenticated_client.get(
        reverse("domains:list"),
        {"hostname": "BUSCAR"},
    )

    assert list(response.context["domains"]) == [matching_domain]


@pytest.mark.django_db
def test_user_can_view_own_domain(authenticated_client, domain):
    response = authenticated_client.get(
        reverse("domains:detail", kwargs={"pk": domain.pk})
    )

    assert response.status_code == 200
    assert response.context["domain"] == domain


@pytest.mark.django_db
@pytest.mark.parametrize(
    "url_name",
    ["domains:detail", "domains:update", "domains:delete"],
)
def test_user_cannot_access_another_users_domain(
    authenticated_client,
    other_user,
    url_name,
):
    foreign_domain = Domain.objects.create(user=other_user, hostname="ajeno.example")

    response = authenticated_client.get(
        reverse(url_name, kwargs={"pk": foreign_domain.pk})
    )

    assert response.status_code == 404


@pytest.mark.django_db
def test_user_can_edit_own_domain(authenticated_client, domain):
    response = authenticated_client.post(
        reverse("domains:update", kwargs={"pk": domain.pk}),
        {
            "hostname": "Actualizado.example",
            "port": 8443,
            "is_active": False,
            "user": "",
        },
    )
    domain.refresh_from_db()

    assert response.status_code == 302
    assert response.url == reverse("domains:detail", kwargs={"pk": domain.pk})
    assert domain.hostname == "actualizado.example"
    assert domain.port == 8443
    assert not domain.is_active


@pytest.mark.django_db
def test_user_cannot_edit_another_users_domain(authenticated_client, other_user):
    foreign_domain = Domain.objects.create(user=other_user, hostname="ajeno.example")

    response = authenticated_client.post(
        reverse("domains:update", kwargs={"pk": foreign_domain.pk}),
        {"hostname": "modificado.example", "port": 443, "is_active": True},
    )

    foreign_domain.refresh_from_db()
    assert response.status_code == 404
    assert foreign_domain.hostname == "ajeno.example"


@pytest.mark.django_db
def test_user_can_delete_own_domain(authenticated_client, domain):
    response = authenticated_client.post(
        reverse("domains:delete", kwargs={"pk": domain.pk})
    )

    assert response.status_code == 302
    assert response.url == reverse("domains:list")
    assert not Domain.objects.filter(pk=domain.pk).exists()


@pytest.mark.django_db
def test_user_cannot_delete_another_users_domain(authenticated_client, other_user):
    foreign_domain = Domain.objects.create(user=other_user, hostname="ajeno.example")

    response = authenticated_client.post(
        reverse("domains:delete", kwargs={"pk": foreign_domain.pk})
    )

    assert response.status_code == 404
    assert Domain.objects.filter(pk=foreign_domain.pk).exists()


@pytest.mark.django_db
def test_create_rejects_duplicate_domain_for_same_user(authenticated_client, domain):
    response = authenticated_client.post(
        reverse("domains:create"),
        {"hostname": "EJEMPLO.com", "port": 443, "is_active": True},
    )

    assert response.status_code == 200
    assert Domain.objects.filter(user=domain.user, hostname="ejemplo.com").count() == 1


@pytest.mark.django_db
def test_different_users_can_register_same_hostname_and_port(
    authenticated_client,
    user,
    other_user,
):
    Domain.objects.create(user=other_user, hostname="compartido.example", port=443)

    response = authenticated_client.post(
        reverse("domains:create"),
        {"hostname": "compartido.example", "port": 443, "is_active": True},
    )

    assert response.status_code == 302
    assert Domain.objects.filter(hostname="compartido.example", port=443).count() == 2


@pytest.mark.django_db
def test_create_rejects_invalid_hostname(authenticated_client):
    response = authenticated_client.post(
        reverse("domains:create"),
        {"hostname": "hostname inválido", "port": 443, "is_active": True},
    )

    assert response.status_code == 200
    assert not Domain.objects.exists()
