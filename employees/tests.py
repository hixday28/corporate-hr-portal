from datetime import date
from io import BytesIO

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from .models import Employee


class EmployeeTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="student", password="Student123!")
        self.employee = Employee.objects.create(
            user=self.user,
            full_name="Иванов Иван Иванович",
            position="Backend Developer",
            department="IT",
            email="ivan@example.com",
            phone="+7 900 000-00-00",
            hire_date=date(2025, 5, 10),
        )

    def test_employee_string_is_full_name(self):
        self.assertEqual(str(self.employee), "Иванов Иван Иванович")

    def test_employee_search_by_department(self):
        self.client.login(username="student", password="Student123!")
        response = self.client.get(reverse("employee_list"), {"department": "IT"})
        self.assertContains(response, "Иванов Иван Иванович")

    def test_employee_search_by_name_does_not_match_every_phone(self):
        Employee.objects.create(
            full_name="Петров Петр Петрович",
            position="Analyst",
            department="Analytics",
            email="petrov@example.com",
            phone="+7 900 111-22-33",
            hire_date=date(2025, 5, 11),
        )
        self.client.login(username="student", password="Student123!")
        response = self.client.get(reverse("employee_list"), {"q": "Иванов"})
        self.assertContains(response, "Иванов Иван Иванович")
        self.assertNotContains(response, "Петров Петр Петрович")

    def test_employee_search_by_cyrillic_name_is_case_insensitive(self):
        self.client.login(username="student", password="Student123!")
        response = self.client.get(reverse("employee_list"), {"q": "иванов"})
        self.assertContains(response, "Иванов Иван Иванович")

    def test_csv_import_creates_employee(self):
        self.client.login(username="student", password="Student123!")
        csv_data = (
            "username,full_name,position,department,email,phone,hire_date,bio\n"
            "petrov,Петров Петр Петрович,Analyst,Analytics,petrov@example.com,+7 900 1,2026-02-01,Test bio\n"
        ).encode("utf-8")
        upload = SimpleUploadedFile("employees.csv", csv_data, content_type="text/csv")
        response = self.client.post(reverse("employee_import"), {"csv_file": upload})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Employee.objects.filter(email="petrov@example.com").exists())

    def test_soft_deleted_employee_is_hidden_from_list(self):
        self.employee.soft_delete()
        self.client.login(username="student", password="Student123!")
        response = self.client.get(reverse("employee_list"))
        self.assertNotContains(response, "Иванов Иван Иванович")

# Create your tests here.
