from datetime import date

from django.contrib.auth.models import User
from django.test import TestCase

from employees.models import Employee
from .models import DevelopmentPlan, DevelopmentTask, Skill


class DevelopmentPlanTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="student")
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

# Create your tests here.
