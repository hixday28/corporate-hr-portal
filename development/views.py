from __future__ import annotations

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import DevelopmentTaskForm
from .models import DevelopmentPlan, DevelopmentTask


@login_required
def development_index(request):
    employee = getattr(request.user, "employee_profile", None)
    if employee and employee.is_deleted:
        employee = None
    plans = DevelopmentPlan.objects.filter(
        employee=employee,
        is_deleted=False,
    ).prefetch_related("skills", "tasks") if employee else []
    plans_data = []
    for plan in plans:
        tasks = list(plan.tasks.filter(is_deleted=False))
        total = len(tasks)
        done = sum(1 for task in tasks if task.status == "done")
        progress = int(done / total * 100) if total else 0
        plans_data.append(
            {
                "plan": plan,
                "skills": list(plan.skills.filter(is_deleted=False)),
                "tasks": tasks,
                "total": total,
                "done": done,
                "progress": progress,
            }
        )
    return render(
        request,
        "development/index.html",
        {
            "employee": employee,
            "plans_data": plans_data,
            "task_status_choices": DevelopmentTask.STATUS_CHOICES,
        },
    )


@login_required
def task_create(request, plan_id: int):
    employee = getattr(request.user, "employee_profile", None)
    if employee and employee.is_deleted:
        employee = None
    plan = get_object_or_404(DevelopmentPlan, pk=plan_id, employee=employee, is_deleted=False)
    form = DevelopmentTaskForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        task = form.save(commit=False)
        task.plan = plan
        task.save()
        return redirect("development_index")
    return render(request, "development/task_form.html", {"form": form, "plan": plan})


@login_required
def task_status_update(request, pk: int):
    employee = getattr(request.user, "employee_profile", None)
    if employee and employee.is_deleted:
        employee = None
    task = get_object_or_404(DevelopmentTask, pk=pk, plan__employee=employee, is_deleted=False, plan__is_deleted=False)
    if request.method == "POST":
        new_status = request.POST.get("status")
        if new_status in dict(DevelopmentTask.STATUS_CHOICES):
            task.status = new_status
            task.save()
    return redirect("development_index")
