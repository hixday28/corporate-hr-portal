from django.contrib import admin

from .models import LeaveRequest


@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):
    list_display = ("employee", "start_date", "end_date", "vacation_type", "status", "created_at")
    list_filter = ("status", "vacation_type")
    search_fields = ("employee__full_name", "comment")

# Register your models here.
