from datetime import date

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from employees.models import Employee
from .models import DevelopmentPlan, DevelopmentTask, Skill


class DevelopmentPlanTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="student", password="Student123!")
        self.employee = Employee.objects.create(
            user=self.user,
            full_name="Горбунов Иван Олегович",
            position="Developer",
            department="IT",
            email="student@example.com",
            phone="+7 900 000-00-00",
            hire_date=date(2026, 1, 10),
        )

    def test_plan_has_many_to_many_skills_and_tasks(self):
        skill = Skill.objects.create(name="Django")
        plan = DevelopmentPlan.objects.create(
            employee=self.employee,
            goal="Развить backend-навыки",
            description="Изучить Django и тестирование",
            deadline=date(2026, 12, 1),
        )
        plan.skills.add(skill)
        DevelopmentTask.objects.create(plan=plan, title="Сделать проект", status="progress")
        self.assertEqual(plan.skills.count(), 1)
        self.assertEqual(plan.tasks.count(), 1)

    def test_task_create_uses_selected_plan(self):
        first_plan = DevelopmentPlan.objects.create(
            employee=self.employee,
            goal="Первый план",
            description="Не должен получить задачу",
            deadline=date(2026, 10, 1),
        )
        second_plan = DevelopmentPlan.objects.create(
            employee=self.employee,
            goal="Второй план",
            description="Должен получить задачу",
            deadline=date(2026, 11, 1),
        )
        self.client.login(username="student", password="Student123!")
        response = self.client.post(
            reverse("development_task_create", args=[second_plan.pk]),
            {"title": "Изучить API", "description": "Практика", "status": "todo"},
        )
        self.assertRedirects(response, reverse("development_index"))
        self.assertFalse(first_plan.tasks.exists())
        self.assertTrue(second_plan.tasks.filter(title="Изучить API").exists())

    def test_task_status_update_requires_owner_plan(self):
        plan = DevelopmentPlan.objects.create(
            employee=self.employee,
            goal="План",
            description="Описание",
            deadline=date(2026, 12, 1),
        )
        task = DevelopmentTask.objects.create(plan=plan, title="Сделать проект", status="todo")
        self.client.login(username="student", password="Student123!")
        response = self.client.post(reverse("development_task_status", args=[task.pk]), {"status": "done"})
        self.assertRedirects(response, reverse("development_index"))
        task.refresh_from_db()
        self.assertEqual(task.status, "done")

    def test_soft_deleted_task_is_hidden_from_development_index(self):
        plan = DevelopmentPlan.objects.create(
            employee=self.employee,
            goal="План",
            description="Описание",
            deadline=date(2026, 12, 1),
        )
        task = DevelopmentTask.objects.create(plan=plan, title="Скрытая задача", status="todo")
        task.soft_delete()
        self.client.login(username="student", password="Student123!")
        response = self.client.get(reverse("development_index"))
        self.assertContains(response, "План")
        self.assertNotContains(response, "Скрытая задача")

# Create your tests here.
