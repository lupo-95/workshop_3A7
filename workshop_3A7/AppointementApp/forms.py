from django import forms

from AppointementApp.models import Appointement


class AppointementForm(forms.ModelForm):
    class Meta:
        model = Appointement
        fields = ['reason', 'appointment_date']
        labels = {
            'reason': 'Raison du rendez-vous',
            'appointment_date': 'Date du rendez-vous',
        }
        widgets = {
            'appointment_date': forms.DateInput(
            attrs={'type': 'date'},
            format='%Y-%m-%d'
            ),
            'reason': forms.Textarea(
                attrs={'rows': 3}
            ),
        }
