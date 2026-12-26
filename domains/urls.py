from django.urls import path

from domains import views

app_name = "domains"

urlpatterns = [
    path("", views.DomainListView.as_view(), name="list"),
    path("nuevo/", views.DomainCreateView.as_view(), name="create"),
    path("<int:pk>/", views.DomainDetailView.as_view(), name="detail"),
    path("<int:pk>/editar/", views.DomainUpdateView.as_view(), name="update"),
    path("<int:pk>/eliminar/", views.DomainDeleteView.as_view(), name="delete"),
]
