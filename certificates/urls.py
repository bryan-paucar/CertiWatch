from django.urls import path

from certificates import views

app_name = "certificates"

urlpatterns = [
    path(
        "dominios/<int:domain_pk>/comprobar/",
        views.ManualCertificateCheckView.as_view(),
        name="check",
    ),
    path(
        "dominios/<int:domain_pk>/historial/",
        views.CertificateHistoryView.as_view(),
        name="history",
    ),
]
