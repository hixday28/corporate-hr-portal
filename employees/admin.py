from django.contrib import admin

from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("full_name", "position", "department", "email", "manager")
    list_filter = ("department", "position")
    search_fields = ("full_name", "email", "department", "position")

# Register your models here.
