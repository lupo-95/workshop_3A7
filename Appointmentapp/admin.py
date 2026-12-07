from datetime import timedelta
from django.utils import timezone

from django.contrib import admin

from AccountApp.models import Doctor
from .models import Appointment

# Register your models here.
class DateAppointementFilter(admin.SimpleListFilter):
    title='date de rendez-vous'
    parameter_name='filter'
    def lookups(self, request, model_admin):
        return (
            ('today', 'today'),
            ('upcoming', 'upcoming'),
            ('week', 'this week'),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
           return queryset.filter(Appointment_date=today)
        if self.value() == 'upcoming':
              return queryset.filter(Appointment_date__gt=today)
        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())
            end= today + timedelta(days=6)
            return queryset.filter(Appointment_date__range=(start, end))
        return queryset


@admin.action(description='Confirmer les rendez-vous sélectionnés')
def confirmed_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')
@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    #inlines = [DoctorPerso,]
    actions = [confirmed_appointment]
    list_display = ('reason', 'status', 'duration_minutes', 'Appointment_date')
    list_filter = ('status', 'Appointment_date', DateAppointementFilter)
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