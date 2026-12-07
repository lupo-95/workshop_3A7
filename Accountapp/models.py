from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, MaxLengthValidator, RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

# Create your models here.
class Specialty(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Specialty'
        verbose_name_plural = 'Specialties'
        def __str__(self):
          return self.name
class User(AbstractUser):
    pass

class Doctor(User):
    licence_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6), MaxLengthValidator(6)]
    )
    phone = models.CharField(max_length=8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    specialities = models.ManyToManyField(Specialty, related_name="doctors")

    class Meta:
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'

    #si la classe specialty était définie apres Doctor il faudrait utiliser :
    # specialities = models.ManyToManyField("AccountApp.Specialty", related_name="doctors")
     # car python lit le fichier ligne / ligne et ne connait pas encore une classe qui nest pas encore definie.


# on declare la variable number_validator pour reutiliser le meme validateur et garder le code propre
number_validator = RegexValidator(
    regex=r'^\d{8}$',
    message="le numéro est incorrect : il doit contenir exactement 8 chiffres"
)

def validate_birth_date(v):
    if v >= timezone.localdate():
        raise ValidationError("la date de naissance doit être inferieure à la date actuelle !!! ")

class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[number_validator]
    )

    phone = models.CharField(max_length=8, validators=[number_validator])
    birth_date = models.DateField(validators=[validate_birth_date])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'