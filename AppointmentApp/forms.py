from django import forms

from .models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["appointment_date", "reason"]
        labels = {
            "appointment_date": "Date du rendez-vous",
            "reason": "Raison / motif",
        }
        widgets = {
            "appointment_date": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
            "reason": forms.Textarea(attrs={"rows": 4}),
        }


class UpdateAppointmentForm(AppointmentForm):
    """Formulaire de modification : date (avec sélecteur) et statut."""

    class Meta(AppointmentForm.Meta):
        fields = ["appointment_date", "status"]
        labels = {
            **AppointmentForm.Meta.labels,
            "status": "Statut",
        }
