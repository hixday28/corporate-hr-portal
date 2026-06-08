from __future__ import annotations

import csv
import io
from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EmployeeImportForm
from .models import Employee


def normalize_search_text(value: str) -> str:
    return " ".join(str(value or "").casefold().split())


def normalize_phone(value: str) -> str:
    return "".join(character for character in str(value or "") if character.isdigit())


def employee_matches_query(employee: Employee, query: str) -> bool:
    text_query = normalize_search_text(query)
    phone_query = normalize_phone(query)
    searchable_fields = [
        employee.full_name,
        employee.position,
        employee.department,
        employee.email,
        employee.phone,
    ]
    if any(text_query in normalize_search_text(field) for field in searchable_fields):
        return True
    return bool(phone_query and phone_query in normalize_phone(employee.phone))


@login_required
def employee_list(request):
    query = request.GET.get("q", "").strip()
    department = request.GET.get("department", "").strip()
    employees = Employee.objects.filter(is_deleted=False).select_related("manager", "user")
    if department:
        employees = employees.filter(department=department)
    employees = employees.order_by("full_name")
    if query:
        employees = [employee for employee in employees if employee_matches_query(employee, query)]
    departments = Employee.objects.filter(is_deleted=False).values_list("department", flat=True).distinct().order_by("department")
    emergency_contacts = Employee.objects.filter(
        is_deleted=False,
        full_name__in=[
            "Демкин Илья Борисович",
            "Паринова Александра Александровна",
            "Кулешова Анна Андреевна",
        ],
    ).order_by("full_name")
    return render(
        request,
        "employees/list.html",
        {
            "employees": employees,
            "departments": departments,
            "query": query,
            "department": department,
            "emergency_contacts": emergency_contacts,
            "employees_count": len(employees) if isinstance(employees, list) else employees.count(),
        },
    )


@login_required
def employee_detail(request, pk: int):
    employee = get_object_or_404(Employee.objects.filter(is_deleted=False).select_related("manager", "user"), pk=pk)
    return render(request, "employees/detail.html", {"employee": employee})


@login_required
def import_employees(request):
    form = EmployeeImportForm(request.POST or None, request.FILES or None)
    report: list[str] = []
    if request.method == "POST" and form.is_valid():
        content = form.cleaned_data["csv_file"].read().decode("utf-8-sig")
        reader = csv.DictReader(io.StringIO(content))
        created = 0
        for row_number, row in enumerate(reader, start=2):
            try:
                username = row.get("username") or row["email"].split("@")[0]
                user, _ = User.objects.get_or_create(
                    username=username,
                    defaults={"email": row["email"], "first_name": row["full_name"].split()[0]},
                )
                Employee.objects.update_or_create(
                    email=row["email"],
                    defaults={
                        "user": user,
                        "full_name": row["full_name"],
                        "position": row["position"],
                        "department": row["department"],
                        "phone": row.get("phone", ""),
                        "hire_date": date.fromisoformat(row["hire_date"]),
                        "bio": row.get("bio", ""),
                    },
                )
                created += 1
            except (KeyError, ValueError) as error:
                report.append(f"Строка {row_number}: пропущена ({error})")
        messages.success(request, f"Импорт завершен. Обработано сотрудников: {created}.")
        if not report:
            report.append("Ошибок импорта не найдено.")
    return render(request, "employees/import.html", {"form": form, "report": report})
