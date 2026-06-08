from __future__ import annotations

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import LeaveRequestForm
from .models import LeaveRequest


@login_required
def kedo_index(request):
    employee = getattr(request.user, "employee_profile", None)
    if employee and employee.is_deleted:
        employee = None
    leave_requests = LeaveRequest.objects.filter(employee=employee, is_deleted=False) if employee else LeaveRequest.objects.none()
    documents = [
        ("Заявление на отпуск", "leave_create", "Оформить отпуск и сохранить заявку в базе"),
        ("Заявление на удаленную работу", None, "Демонстрационная карточка кадрового сервиса"),
        ("Справка с места работы", None, "Шаблон запроса справки для сотрудника"),
        ("Изменение персональных данных", None, "Заявка на обновление профиля"),
    ]
    return render(request, "kedo/index.html", {"documents": documents, "leave_requests": leave_requests})


@login_required
def leave_create(request):
    employee = getattr(request.user, "employee_profile", None)
    if employee is None or employee.is_deleted:
        return render(request, "kedo/no_employee.html")
    form = LeaveRequestForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        leave_request = form.save(commit=False)
        leave_request.employee = employee
        leave_request.save()
        return redirect("leave_detail", pk=leave_request.pk)
    return render(request, "kedo/leave_form.html", {"form": form})


@login_required
def leave_detail(request, pk: int):
    employee = getattr(request.user, "employee_profile", None)
    if employee and employee.is_deleted:
        employee = None
    leave_request = get_object_or_404(LeaveRequest, pk=pk, employee=employee, is_deleted=False)
    return render(request, "kedo/leave_detail.html", {"leave_request": leave_request})
