from django.db import models

from config.models import SoftDeleteModel
from employees.models import Employee


class Skill(SoftDeleteModel):
    name = models.CharField("Навык", max_length=100, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Навык"
        verbose_name_plural = "Навыки"

    def __str__(self) -> str:
        return self.name


class DevelopmentPlan(SoftDeleteModel):
    STATUS_CHOICES = [
        ("planned", "Запланирован"),
        ("active", "В работе"),
        ("completed", "Завершен"),
    ]

    employee = models.ForeignKey(
        Employee,
        verbose_name="Сотрудник",
        on_delete=models.PROTECT,
        related_name="development_plans",
    )
    goal = models.CharField("Цель развития", max_length=180)
    description = models.TextField("Описание")
    deadline = models.DateField("Дедлайн")
    status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default="active")
    manager_comment = models.TextField("Комментарий руководителя", blank=True)
    skills = models.ManyToManyField(Skill, verbose_name="Навыки", blank=True, related_name="plans")

    class Meta:
        ordering = ["deadline"]
        verbose_name = "Индивидуальный план развития"
        verbose_name_plural = "Индивидуальные планы развития"

    def __str__(self) -> str:
        return f"{self.employee}: {self.goal}"


class DevelopmentTask(SoftDeleteModel):
    STATUS_CHOICES = [
        ("todo", "К выполнению"),
        ("progress", "В процессе"),
        ("done", "Выполнено"),
    ]

    plan = models.ForeignKey(
        DevelopmentPlan,
        verbose_name="План развития",
        on_delete=models.PROTECT,
        related_name="tasks",
    )
    title = models.CharField("Название задачи", max_length=160)
    description = models.TextField("Описание", blank=True)
    status = models.CharField("Статус выполнения", max_length=20, choices=STATUS_CHOICES, default="todo")

    class Meta:
        ordering = ["id"]
        verbose_name = "Задача развития"
        verbose_name_plural = "Задачи развития"

    def __str__(self) -> str:
        return self.title

# Create your models here.
