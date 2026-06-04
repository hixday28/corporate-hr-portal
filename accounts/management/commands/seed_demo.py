from __future__ import annotations

import os
import csv
from datetime import date, timedelta

from django.conf import settings
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.utils import timezone

from development.models import DevelopmentPlan, DevelopmentTask, Skill
from employees.models import Employee
from kedo.models import LeaveRequest
from news.models import News


class Command(BaseCommand):
    help = "Создает демо-данные HR-портала"

    def handle(self, *args, **options):
        admin_password = os.getenv("DEMO_ADMIN_PASSWORD")
        employee_password = os.getenv("DEMO_EMPLOYEE_PASSWORD")
        if not admin_password or not employee_password:
            self.stderr.write(
                self.style.WARNING(
                    "DEMO_ADMIN_PASSWORD и DEMO_EMPLOYEE_PASSWORD не заданы. "
                    "Пользователи будут созданы без смены пароля."
                )
            )

        admin, _ = User.objects.get_or_create(
            username="admin",
            defaults={
                "email": "admin@example.com",
                "first_name": "Иван",
                "last_name": "Горбунов",
                "is_staff": True,
                "is_superuser": True,
            },
        )
        admin.email = "admin@example.com"
        admin.first_name = "Иван"
        admin.last_name = "Горбунов"
        admin.is_staff = True
        admin.is_superuser = True
        if admin_password:
            admin.set_password(admin_password)
        admin.save()

        student, _ = User.objects.get_or_create(
            username="student",
            defaults={"email": "student@example.com", "first_name": "Иван", "last_name": "Горбунов"},
        )
        if employee_password:
            student.set_password(employee_password)
        student.save()

        hr_user, _ = User.objects.get_or_create(username="hr", defaults={"email": "hr@example.com", "first_name": "Анна"})
        if employee_password:
            hr_user.set_password(employee_password)
        hr_user.save()

        hr_employee, _ = Employee.objects.update_or_create(
            email="hr@example.com",
            defaults={
                "user": hr_user,
                "full_name": "Петрова Анна Сергеевна",
                "position": "HR business partner",
                "department": "HR",
                "phone": "+7 495 100-20-30",
                "hire_date": date(2020, 4, 12),
                "bio": "Помогает сотрудникам с адаптацией, развитием и кадровыми процессами.",
            },
        )
        student_employee, _ = Employee.objects.update_or_create(
            email="student@example.com",
            defaults={
                "user": student,
                "full_name": "Горбунов Иван Олегович",
                "position": "Junior Python Developer",
                "department": "Цифровые продукты",
                "phone": "+7 999 120-45-67",
                "hire_date": date(2026, 2, 10),
                "manager": hr_employee,
                "bio": "Разрабатывает внутренние сервисы и изучает Django, HTTP и клиент-серверное взаимодействие.",
            },
        )
        Employee.objects.update_or_create(
            email="admin@example.com",
            defaults={
                "user": admin,
                "full_name": "Горбунов Иван Олегович",
                "position": "Руководитель HR-портала",
                "department": "Цифровые продукты",
                "phone": "+7 999 000-10-20",
                "hire_date": date(2026, 1, 15),
                "manager": hr_employee,
                "bio": "Тестовый администратор портала для защиты проекта.",
            },
        )

        employees = [
            ("Смирнов Павел Андреевич", "Backend Developer", "Цифровые продукты", "pavel@example.com"),
            ("Кузнецова Мария Игоревна", "Системный аналитик", "Аналитика", "maria@example.com"),
            ("Николаев Дмитрий Романович", "Инженер поддержки", "IT-поддержка", "dmitry@example.com"),
            ("Орлова Екатерина Викторовна", "Специалист по обучению", "HR", "ekaterina@example.com"),
        ]
        for index, (full_name, position, department, email) in enumerate(employees, start=1):
            Employee.objects.update_or_create(
                email=email,
                defaults={
                    "full_name": full_name,
                    "position": position,
                    "department": department,
                    "phone": f"+7 495 100-2{index}-0{index}",
                    "hire_date": date(2021 + index % 3, index, min(index + 5, 25)),
                    "manager": hr_employee if department == "HR" else student_employee,
                    "bio": "Участник корпоративных проектов и внутренних инициатив.",
                },
            )

        address_book_path = settings.BASE_DIR / "csv_imports" / "address_book_employees.csv"
        if address_book_path.exists():
            with address_book_path.open(encoding="utf-8-sig", newline="") as file:
                for row in csv.DictReader(file):
                    Employee.objects.update_or_create(
                        email=row["email"],
                        defaults={
                            "full_name": row["full_name"],
                            "position": row["position"],
                            "department": row["department"],
                            "phone": row["phone"],
                            "hire_date": date.fromisoformat(row["hire_date"]),
                            "bio": row.get("bio", ""),
                        },
                    )

        categories = ["company", "hr", "it", "events"]
        for index in range(1, 25):
            News.objects.update_or_create(
                title=f"Корпоративная новость {index}",
                defaults={
                    "text": "Короткое объявление для сотрудников: обновлены процессы, опубликованы полезные материалы и запланированы внутренние мероприятия.",
                    "published_at": timezone.now() - timedelta(hours=index * 5),
                    "author": hr_user,
                    "category": categories[index % len(categories)],
                },
            )

        LeaveRequest.objects.get_or_create(
            employee=student_employee,
            start_date=date(2026, 7, 1),
            end_date=date(2026, 7, 14),
            vacation_type="annual",
            defaults={"comment": "Плановый летний отпуск", "status": "sent"},
        )

        python_skill, _ = Skill.objects.get_or_create(name="Python")
        django_skill, _ = Skill.objects.get_or_create(name="Django")
        communication_skill, _ = Skill.objects.get_or_create(name="Коммуникация")
        plan, _ = DevelopmentPlan.objects.update_or_create(
            employee=student_employee,
            goal="Уверенно разрабатывать внутренние Django-сервисы",
            defaults={
                "description": "Закрепить основы backend-разработки, шаблонов Django, API и тестирования.",
                "deadline": date(2026, 12, 20),
                "status": "active",
                "manager_comment": "Сделать акцент на качестве кода и самостоятельной проверке результата.",
            },
        )
        plan.skills.set([python_skill, django_skill, communication_skill])
        for title, status in [
            ("Повторить Django Templates", "done"),
            ("Разобрать REST API и Swagger", "progress"),
            ("Подготовить мини-проект для зачета", "todo"),
        ]:
            DevelopmentTask.objects.get_or_create(plan=plan, title=title, defaults={"status": status, "description": "Учебная задача индивидуального плана развития."})

        self.stdout.write(self.style.SUCCESS("Демо-данные созданы. Тестовые пароли берутся из .env."))
