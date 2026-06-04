from __future__ import annotations

from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import DevelopmentTaskForm
from .models import DevelopmentPlan


@login_required
def development_index(request):
    employee = getattr(request.user, "employee_profile", None)
    plans = DevelopmentPlan.objects.filter(employee=employee).prefetch_related("skills", "tasks") if employee else []
    return render(request, "development/index.html", {"employee": employee, "plans": plans})


@login_required
def task_create(request):
    employee = getattr(request.user, "employee_profile", None)
    plan = DevelopmentPlan.objects.filter(employee=employee).first() if employee else None
    form = DevelopmentTaskForm(request.POST or None)
    if request.method == "POST" and form.is_valid() and plan:
        task = form.save(commit=False)
        task.plan = plan
        task.save()
        return redirect("development_index")
    return render(request, "development/task_form.html", {"form": form, "plan": plan})
