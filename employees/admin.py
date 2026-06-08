from django.contrib import admin

from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("full_name", "position", "department", "email", "manager", "is_deleted", "deleted_at")
    list_filter = ("department", "position", "is_deleted")
    search_fields = ("full_name", "email", "department", "position")
    actions = ["soft_delete_selected"]

    def get_actions(self, request):
        actions = super().get_actions(request)
        actions.pop("delete_selected", None)
        return actions

    def delete_model(self, request, obj):
        obj.soft_delete()

    def delete_queryset(self, request, queryset):
        for employee in queryset:
            employee.soft_delete()

    @admin.action(description="Пометить выбранных сотрудников как удаленных")
    def soft_delete_selected(self, request, queryset):
        for employee in queryset:
            employee.soft_delete()

# Register your models here.
