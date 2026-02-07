from django.db import models

from appointments.models import Appointment

# Create your models here.
class Bill(models.Model):
    appointment = models.ForeignKey(
        Appointment,
        on_delete=models.CASCADE,
        related_name="bills"
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20,choices=[
        ("PENDING",'pending'),
        ("PAID",'paid'),
    ],
    default="PENDING"
    )
    created_at = models.DateTimeField(auto_now_add=True)