from django.db import models

# Create your models here.
class Appointment(models.Model):
    patient_name = models.CharField(max_length=100)
    doctor_name = models.CharField(max_length=100)
    appointment_time = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add =True)