from django.contrib import admin

from .models import News


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "author", "published_at")
    list_filter = ("category", "published_at")
    search_fields = ("title", "text")
    date_hierarchy = "published_at"

# Register your models here.
