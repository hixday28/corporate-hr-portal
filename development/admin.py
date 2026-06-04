from django.contrib import admin

from .models import DevelopmentPlan, DevelopmentTask, Skill


class DevelopmentTaskInline(admin.TabularInline):
    model = DevelopmentTask
    extra = 0


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(DevelopmentPlan)
class DevelopmentPlanAdmin(admin.ModelAdmin):
    list_display = ("employee", "goal", "deadline", "status")
    list_filter = ("status", "skills")
    search_fields = ("employee__full_name", "goal", "description")
    filter_horizontal = ("skills",)
    inlines = [DevelopmentTaskInline]


@admin.register(DevelopmentTask)
class DevelopmentTaskAdmin(admin.ModelAdmin):
    list_display = ("title", "plan", "status")
    list_filter = ("status",)
    search_fields = ("title", "description")

# Register your models here.
