from django.db import models
from Accountapp.models import Doctor,Patient
from django.utils import timezone
from django.core.exceptions import ValidationError

# Create your models here.

class Appointment(models.Model):

    class Status(models.TextChoices):
        PENDING = "PENDING", "En attente"
        CONFIRMED = "CONFIRMED", "Confirmé"
        CANCELLED = "CANCELLED", "Annulé"

    reason = models.TextField()
    prescription = models.FileField(blank=True, upload_to='prescriptions/')
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    # deuxieme méthode : 
    # status = models.CharField(max_length=10, choices=[("PENDING","En attente"),("CONFIRMED","Confirmé")], default="PENDING")

    duration_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateField()
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name="appointments")
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="appointments")
    
    def clean(self):
        modified_date = self._state.adding or (
            Appointment.objects.filter(
                pk=self.pk, appointment_date=self.appointment_date
            ).exists()
        )
        if modified_date and self.appointment_date <= timezone.localdate():
            raise ValidationError("la date du rendez vous doit être postérieur à la date d'aujourdhui")
    class Meta:
        verbose_name = 'Appointment'
        verbose_name_plural = 'Appointments'
        ordering = ["appointment_date"]
        constraints = [
            models.UniqueConstraint(
                fields=["doctor", "appointment_date"],
                name="unicite_doctor_date",
                violation_error_message="Ce docteur possède déjà un rdv à cette date !"
            )
        ]
    
    def __str__(self):
        return f"le rdv est pour la raison {self.reason}"
