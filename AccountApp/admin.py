from django.contrib import admin

from AppointmentApp.models import Appointment

from .models import *
from django.contrib.auth.admin import UserAdmin

# Register your models here.
@admin.register(User)
#admin.site.register(User, UserAdmin)
class UserAdminPerso(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('informations', {
            'fields': ('email','first_name', 'last_name')
        }),
    )
#class ApointmentStacked(admin.StackedInline):
class ApointmentStacked(admin.TabularInline):
    model = Appointment
    extra = 1
class DoctorPersoClass(admin.ModelAdmin):
    inlines = [ApointmentStacked,]
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)  
        return super().save_model(request, obj, form, change)
admin.site.register(Doctor,DoctorPersoClass)
admin.site.register(Patient)
admin.site.register(Specialty)
