from django.contrib import admin

from AppointmentApp.models import Appointment

from .models import *

# Register your models here.
admin.site.register(User)
#class ApointmentStacked(admin.StackedInline):
class ApointmentStacked(admin.TabularInline):
    model = Appointment
    extra = 1
class DoctorPersoClass(admin.ModelAdmin):
    inlines = [ApointmentStacked,]
admin.site.register(Doctor,DoctorPersoClass)
admin.site.register(Patient)
admin.site.register(Specialty)
