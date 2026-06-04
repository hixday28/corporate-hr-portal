from datetime import date

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from employees.models import Employee


class AuthenticationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="student", password="Student123!")
        self.employee = Employee.objects.create(
            user=self.user,
            full_name="Горбунов Илья Олегович",
            position="Junior Developer",
            department="IT",
            email="student@example.com",
            phone="+7 999 111-22-33",
            hire_date=date(2026, 1, 10),
        )

    def test_login_redirects_to_dashboard(self):
        response = self.client.post(reverse("login"), {"username": "student", "password": "Student123!"})
        self.assertRedirects(response, reverse("dashboard"))

    def test_dashboard_requires_auth(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_dashboard_shows_employee_profile(self):
        self.client.login(username="student", password="Student123!")
        response = self.client.get(reverse("dashboard"))
        self.assertContains(response, "Горбунов Илья Олегович")
        self.assertContains(response, "Junior Developer")

# Create your tests here.
