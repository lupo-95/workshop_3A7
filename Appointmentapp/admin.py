from django.contrib import admin
from .models import Appointment
from django.utils import timezone
from datetime import timedelta
# Register your models here.
class DateAppointementFilter(admin.SimpleListFilter):
    title='date du rendez-vous'
    parameter_name='filter'
    def lookups(self, request, model_admin):
        return [('today','Today')
                ,('upcoming','Upcoming appointement')
                ,('week','this week')]
    
    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
            return queryset.filter(appointment_date=today)
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=today)
        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)
            return queryset.filter(appointment_date__range=(start, end))
        return queryset
     

@admin.action(description="make them confirmed")
def confirmed_appointment(model, req, queryset):
    queryset.update(status="CONFIRMED")

@admin.action(description="make them cancelled")
def cancelled_appointment(model, req, queryset):
    queryset.update(status="CANCELLED")

#@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions = [confirmed_appointment, cancelled_appointment]
    list_display = ('reason', 'status', 'duration_minutes', 'appointment_date', 'doctor', 'patient')
    list_filter = ('status', 'appointment_date',DateAppointementFilter)
    list_editable = ('status',)
    search_fields = ('status', 'reason', 'doctor__username', 'patient__username')
    date_hierarchy = 'appointment_date'
    list_per_page = 2
    ordering = ('-appointment_date',)
    fieldsets = (
        ('Description', {
            'fields': ('reason', 'status', 'prescription')
        }),
        ('Date + duration', {
            'fields': ('appointment_date', 'duration_minutes')
        }),
        ('Patients/Doctors', {
            'fields': ('patient', 'doctor')
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')

admin.site.register(Appointment, AppointmentAdminPers)
