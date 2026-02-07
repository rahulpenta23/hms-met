from django.contrib import admin
from .models import Bill
# Register your models here.

@admin.register(Bill)
class AppointmentAdmin(admin.ModelAdmin):
    list_display =("id","appointment","amount","status")
    search_fields =("status",)
