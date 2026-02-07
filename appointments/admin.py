from django.contrib import admin
from .models import Appointment
# Register your models here.

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display =("patient_name","doctor_name","appointment_time")
    search_fields =("patient_name","doctor_name")
