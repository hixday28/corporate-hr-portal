from django.db import models
from employees.models import Employee


class LeaveRequest(models.Model):
    VACATION_TYPES = [
        ("annual", "Ежегодный оплачиваемый"),
        ("unpaid", "Без сохранения заработной платы"),
        ("study", "Учебный отпуск"),
        ("sick", "Больничный"),
    ]

    STATUS_CHOICES = [
        ("draft", "Черновик"),
        ("sent", "Отправлено"),
        ("approved", "Согласовано"),
        ("rejected", "Отклонено"),
    ]

    employee = models.ForeignKey(
        Employee,
        verbose_name="Сотрудник",
        on_delete=models.CASCADE,
        related_name="leave_requests",
    )
    start_date = models.DateField("Дата начала")
    end_date = models.DateField("Дата окончания")
    vacation_type = models.CharField("Тип отпуска", max_length=30, choices=VACATION_TYPES)
    comment = models.TextField("Комментарий", blank=True)
    status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default="sent")
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Заявка на отпуск"
        verbose_name_plural = "Заявки на отпуск"

    def __str__(self) -> str:
        return f"{self.employee} с {self.start_date} по {self.end_date}"

# Create your models here.
