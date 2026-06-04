from datetime import date

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from employees.models import Employee
from .models import LeaveRequest


class LeaveRequestTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="student", password="Student123!")
        self.employee = Employee.objects.create(
            user=self.user,
            full_name="Горбунов Илья Олегович",
            position="Developer",
            department="IT",
            email="student@example.com",
            phone="+7 900 000-00-00",
            hire_date=date(2026, 1, 10),
        )

    def test_leave_request_string_contains_employee(self):
        request = LeaveRequest.objects.create(
            employee=self.employee,
            start_date=date(2026, 7, 1),
            end_date=date(2026, 7, 5),
            vacation_type="annual",
        )
        self.assertIn("Горбунов", str(request))

    def test_create_leave_request(self):
        self.client.login(username="student", password="Student123!")
        response = self.client.post(
            reverse("leave_create"),
            {
                "start_date": "2026-07-01",
                "end_date": "2026-07-10",
                "vacation_type": "annual",
                "comment": "Плановый отпуск",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(LeaveRequest.objects.count(), 1)

    def test_invalid_leave_dates_are_rejected(self):
        self.client.login(username="student", password="Student123!")
        response = self.client.post(
            reverse("leave_create"),
            {
                "start_date": "2026-07-10",
                "end_date": "2026-07-01",
                "vacation_type": "annual",
            },
        )
        self.assertContains(response, "Дата окончания не может быть раньше даты начала.")

# Create your tests here.
