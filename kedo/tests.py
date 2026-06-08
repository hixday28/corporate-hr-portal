from datetime import date, timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from employees.models import Employee
from .models import LeaveRequest


class LeaveRequestTests(TestCase):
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

    def test_leave_request_string_contains_employee(self):
        today = timezone.localdate()
        request = LeaveRequest.objects.create(
            employee=self.employee,
            start_date=today + timedelta(days=10),
            end_date=today + timedelta(days=14),
            vacation_type="annual",
        )
        self.assertIn("Горбунов", str(request))
        self.assertTrue(request.request_number.startswith(f"REQ-{request.created_at.year}-"))

    def test_create_leave_request(self):
        today = timezone.localdate()
        self.client.login(username="student", password="Student123!")
        response = self.client.post(
            reverse("leave_create"),
            {
                "start_date": (today + timedelta(days=10)).isoformat(),
                "end_date": (today + timedelta(days=19)).isoformat(),
                "vacation_type": "annual",
                "comment": "Плановый отпуск",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(LeaveRequest.objects.count(), 1)

    def test_invalid_leave_dates_are_rejected(self):
        today = timezone.localdate()
        self.client.login(username="student", password="Student123!")
        response = self.client.post(
            reverse("leave_create"),
            {
                "start_date": (today + timedelta(days=10)).isoformat(),
                "end_date": (today + timedelta(days=1)).isoformat(),
                "vacation_type": "annual",
            },
        )
        self.assertContains(response, "Дата окончания не может быть раньше даты начала.")

    def test_leave_request_start_date_cannot_be_in_past(self):
        today = timezone.localdate()
        self.client.login(username="student", password="Student123!")
        response = self.client.post(
            reverse("leave_create"),
            {
                "start_date": (today - timedelta(days=1)).isoformat(),
                "end_date": (today + timedelta(days=5)).isoformat(),
                "vacation_type": "annual",
            },
        )
        self.assertContains(response, "Дата начала отпуска не может быть раньше текущей даты.")

    def test_leave_request_cannot_be_longer_than_sixty_days(self):
        today = timezone.localdate()
        self.client.login(username="student", password="Student123!")
        response = self.client.post(
            reverse("leave_create"),
            {
                "start_date": (today + timedelta(days=1)).isoformat(),
                "end_date": (today + timedelta(days=61)).isoformat(),
                "vacation_type": "annual",
            },
        )
        self.assertContains(response, "Продолжительность отпуска не может быть больше 60 календарных дней.")

    def test_leave_request_cannot_be_more_than_year_ahead(self):
        today = timezone.localdate()
        self.client.login(username="student", password="Student123!")
        response = self.client.post(
            reverse("leave_create"),
            {
                "start_date": (today + timedelta(days=366)).isoformat(),
                "end_date": (today + timedelta(days=367)).isoformat(),
                "vacation_type": "annual",
            },
        )
        self.assertContains(response, "Дата начала отпуска не может быть дальше чем на 1 год.")

    def test_soft_deleted_leave_request_is_hidden(self):
        today = timezone.localdate()
        leave_request = LeaveRequest.objects.create(
            employee=self.employee,
            start_date=today + timedelta(days=10),
            end_date=today + timedelta(days=12),
            vacation_type="annual",
        )
        leave_request.soft_delete()
        self.client.login(username="student", password="Student123!")
        response = self.client.get(reverse("kedo_index"))
        self.assertNotContains(response, leave_request.request_number)

# Create your tests here.
