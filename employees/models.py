from django.conf import settings
from django.db import models

from config.models import SoftDeleteModel


class Employee(SoftDeleteModel):
    full_name = models.CharField("ФИО", max_length=160)
    position = models.CharField("Должность", max_length=120)
    department = models.CharField("Отдел", max_length=120)
    email = models.EmailField("Email", unique=True)
    phone = models.CharField("Телефон", max_length=40)
    bio = models.TextField("Краткая информация", blank=True)
    hire_date = models.DateField("Дата приема")
    manager = models.ForeignKey(
        "self",
        verbose_name="Руководитель",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="team_members",
    )
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        verbose_name="Пользователь",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="employee_profile",
    )

    class Meta:
        ordering = ["full_name"]
        verbose_name = "Сотрудник"
        verbose_name_plural = "Сотрудники"

    def __str__(self) -> str:
        return self.full_name

# Create your models here.
