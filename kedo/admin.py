from django.contrib import admin

from .models import LeaveRequest


@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):
    list_display = ("request_number", "employee", "start_date", "end_date", "vacation_type", "status", "created_at", "updated_at", "is_deleted", "deleted_at")
    list_filter = ("status", "vacation_type", "is_deleted")
    search_fields = ("employee__full_name", "comment")
    actions = ["soft_delete_selected"]

    def get_actions(self, request):
        actions = super().get_actions(request)
        actions.pop("delete_selected", None)
        return actions

    def delete_model(self, request, obj):
        obj.soft_delete()

    def delete_queryset(self, request, queryset):
        for leave_request in queryset:
            leave_request.soft_delete()

    @admin.action(description="Пометить выбранные заявки как удаленные")
    def soft_delete_selected(self, request, queryset):
        for leave_request in queryset:
            leave_request.soft_delete()

# Register your models here.
