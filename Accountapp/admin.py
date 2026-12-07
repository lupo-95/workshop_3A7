from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import *
from Appointmentapp.models import Appointment

# Register your models here.

#class AppointmentStacked(admin.StackedInline):
class AppointmentStacked(admin.TabularInline):
    model = Appointment
    extra = 1


class UserAdminPero(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('username',)


class SpecialtyAdminPero(admin.ModelAdmin):
    list_display = ('name', 'get_doctors_count', 'created_at', 'updated_at')    
    search_fields = ('name',)
    ordering = ('name',)
    readonly_fields = ('created_at', 'updated_at')

    @admin.display(description='Doctors')
    def get_doctors_count(self, obj):
        return obj.doctors.count()

class DoctorAdminPero(UserAdmin):
    inlines = [AppointmentStacked]
    list_display = ('username', 'first_name', 'last_name', 'licence_number', 'phone', 'get_specialities')
    list_filter = ('specialities', 'is_active')
    search_fields = ('username', 'first_name', 'last_name', 'licence_number', 'phone')
    ordering = ('username',)
    filter_horizontal = UserAdmin.filter_horizontal + ('specialities',)
    fieldsets = UserAdmin.fieldsets + (
        ('Doctor info', {
            'fields': ('licence_number', 'phone', 'specialities')
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Doctor info', {
            'fields': ('licence_number', 'phone', 'specialities')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')

    @admin.display(description='Specialities')
    def get_specialities(self, obj):
        return ", ".join(s.name for s in obj.specialities.all())


class PatientAdminPero(UserAdmin):
    inlines = [AppointmentStacked]
    list_display = ('username', 'first_name', 'last_name', 'national_id', 'phone', 'birth_date')
    list_filter = ('birth_date', 'is_active')
    search_fields = ('username', 'first_name', 'last_name', 'national_id', 'phone')
    ordering = ('username',)
    fieldsets = UserAdmin.fieldsets + (
        ('Patient info', {
            'fields': ('national_id', 'phone', 'birth_date')
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Patient info', {
            'fields': ('national_id', 'phone', 'birth_date')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


admin.site.register(User, UserAdminPero)
admin.site.register(Doctor, DoctorAdminPero)
admin.site.register(Patient, PatientAdminPero)
admin.site.register(Specialty, SpecialtyAdminPero)
