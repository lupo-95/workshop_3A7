from django.contrib import admin

from AccountApp.models import Doctor
from .models import Appointment

# Register your models here.
@admin.action(description='Confirmer les rendez-vous sélectionnés')
def confirmed_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')
@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    #inlines = [DoctorPerso,]
    actions = [confirmed_appointment]
    list_display = ('reason', 'status', 'duration_minutes', 'Appointment_date')
    list_filter = ('status', 'Appointment_date')
    list_editable = ('status',)
    search_fields = ('reason', 'status') 
    list_per_page = 2
    ordering = ('-Appointment_date',)
    fieldsets = (
        ('Description', {
            'fields': ('reason', 'status' , 'prescription')
        }),
        ('date + duration', {
            'fields': ('Appointment_date', 'duration_minutes')
        }),
        ('Patient/Doctor', {
            'fields': ('patient','doctor')
        }),
        ('Panification', {
            'fields': ('created_at', 'updated_at')
        })
    )
    readonly_fields = ('created_at', 'updated_at')
#admin.site.register(Appointment, AppointmentAdminPers)