from django.conf import settings
from django.db import models

from config.models import SoftDeleteModel


class News(SoftDeleteModel):
    CATEGORY_CHOICES = [
        ("company", "Компания"),
        ("hr", "HR"),
        ("it", "IT"),
        ("events", "События"),
    ]

    title = models.CharField("Заголовок", max_length=180)
    text = models.TextField("Текст")
    published_at = models.DateTimeField("Дата публикации")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="Автор",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="news_items",
    )
    category = models.CharField("Категория", max_length=40, choices=CATEGORY_CHOICES)

    class Meta:
        ordering = ["-published_at"]
        verbose_name = "Новость"
        verbose_name_plural = "Новости"

    def __str__(self) -> str:
        return self.title

# Create your models here.
