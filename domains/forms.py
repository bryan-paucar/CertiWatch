from django import forms

from domains.models import Domain


class DomainForm(forms.ModelForm):
    class Meta:
        model = Domain
        fields = ("hostname", "port", "is_active")
        labels = {
            "hostname": "Nombre de host",
            "port": "Puerto",
            "is_active": "Supervisión activa",
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user is not None:
            self.instance.user = user

    def _get_validation_exclusions(self):
        exclude = super()._get_validation_exclusions()
        if self.instance.user_id is not None:
            exclude.discard("user")
        return exclude
