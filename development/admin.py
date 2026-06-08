from django.contrib import admin

from .models import DevelopmentPlan, DevelopmentTask, Skill


class DevelopmentTaskInline(admin.TabularInline):
    model = DevelopmentTask
    extra = 0


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "is_deleted", "deleted_at")
    list_filter = ("is_deleted",)
    search_fields = ("name",)
    actions = ["soft_delete_selected"]

    def get_actions(self, request):
        actions = super().get_actions(request)
        actions.pop("delete_selected", None)
        return actions

    def delete_model(self, request, obj):
        obj.soft_delete()

    def delete_queryset(self, request, queryset):
        for skill in queryset:
            skill.soft_delete()

    @admin.action(description="Пометить выбранные навыки как удаленные")
    def soft_delete_selected(self, request, queryset):
        for skill in queryset:
            skill.soft_delete()


@admin.register(DevelopmentPlan)
class DevelopmentPlanAdmin(admin.ModelAdmin):
    list_display = ("employee", "goal", "deadline", "status", "is_deleted", "deleted_at")
    list_filter = ("status", "skills", "is_deleted")
    search_fields = ("employee__full_name", "goal", "description")
    filter_horizontal = ("skills",)
    inlines = [DevelopmentTaskInline]
    actions = ["soft_delete_selected"]

    def get_actions(self, request):
        actions = super().get_actions(request)
        actions.pop("delete_selected", None)
        return actions

    def delete_model(self, request, obj):
        obj.soft_delete()

    def delete_queryset(self, request, queryset):
        for plan in queryset:
            plan.soft_delete()

    @admin.action(description="Пометить выбранные планы как удаленные")
    def soft_delete_selected(self, request, queryset):
        for plan in queryset:
            plan.soft_delete()


@admin.register(DevelopmentTask)
class DevelopmentTaskAdmin(admin.ModelAdmin):
    list_display = ("title", "plan", "status", "is_deleted", "deleted_at")
    list_filter = ("status", "is_deleted")
    search_fields = ("title", "description")
    actions = ["soft_delete_selected"]

    def get_actions(self, request):
        actions = super().get_actions(request)
        actions.pop("delete_selected", None)
        return actions

    def delete_model(self, request, obj):
        obj.soft_delete()

    def delete_queryset(self, request, queryset):
        for task in queryset:
            task.soft_delete()

    @admin.action(description="Пометить выбранные задачи как удаленные")
    def soft_delete_selected(self, request, queryset):
        for task in queryset:
            task.soft_delete()

# Register your models here.
