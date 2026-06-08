from django.contrib import admin

from .models import News


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "author", "published_at", "is_deleted", "deleted_at")
    list_filter = ("category", "published_at", "is_deleted")
    search_fields = ("title", "text")
    date_hierarchy = "published_at"
    actions = ["soft_delete_selected"]

    def get_actions(self, request):
        actions = super().get_actions(request)
        actions.pop("delete_selected", None)
        return actions

    def delete_model(self, request, obj):
        obj.soft_delete()

    def delete_queryset(self, request, queryset):
        for news_item in queryset:
            news_item.soft_delete()

    @admin.action(description="Пометить выбранные новости как удаленные")
    def soft_delete_selected(self, request, queryset):
        for news_item in queryset:
            news_item.soft_delete()

# Register your models here.
