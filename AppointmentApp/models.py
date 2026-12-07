from django.db import models
from AccountApp.models import Doctor, Patient
from django.utils import timezone
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.core.validators import MinLengthValidator
from django.core.validators import MaxLengthValidator
# Create your models here.

class Appointment(models.Model):
    reason = models.TextField()
    prescription = models.FileField(upload_to='prescriptions/',
                                     null=True,
                                       blank=True)
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    duration_minutes = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    Appointment_date = models.DateTimeField()
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    def clean(self):
        modified_date = self._state.adding or(
        Appointment.objects.filter(
            pk=self.pk,
            Appointment_date=self.Appointment_date,
        ).exists()
        )
        if modified_date and self.Appointment_date <= timezone.now():
            raise ValidationError("La date du rendez-vous doit être dans le futur.")
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'Appointment_date'],
                name="unique_appointment_per_doctor_per_time",
                violation_error_message="Un rendez-vous existe déjà pour ce médecin à cette date et heure."
            )
        ]
    def __str__(self):
        return f"Rendez-vous pour le raison {self.reason} avec {self.doctor.username} pour {self.patient.username} le {self.Appointment_date.strftime('%Y-%m-%d %H:%M')}"