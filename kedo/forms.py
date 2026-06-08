from datetime import timedelta

from django import forms
from django.utils import timezone

from .models import LeaveRequest


MAX_FUTURE_DAYS = 365
MAX_VACATION_DAYS = 60


class LeaveRequestForm(forms.ModelForm):
    class Meta:
        model = LeaveRequest
        fields = ["start_date", "end_date", "vacation_type", "comment"]
        widgets = {
            "start_date": forms.DateInput(attrs={"type": "date"}),
            "end_date": forms.DateInput(attrs={"type": "date"}),
            "comment": forms.Textarea(attrs={"rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        today = timezone.localdate()
        max_date = today + timedelta(days=MAX_FUTURE_DAYS)
        for field_name in ("start_date", "end_date"):
            self.fields[field_name].widget.attrs.update(
                {
                    "min": today.isoformat(),
                    "max": max_date.isoformat(),
                }
            )

    def clean(self):
        cleaned = super().clean()
        start_date = cleaned.get("start_date")
        end_date = cleaned.get("end_date")
        today = timezone.localdate()
        max_date = today + timedelta(days=MAX_FUTURE_DAYS)

        if start_date and start_date < today:
            self.add_error("start_date", "Дата начала отпуска не может быть раньше текущей даты.")
        if start_date and start_date > max_date:
            self.add_error("start_date", "Дата начала отпуска не может быть дальше чем на 1 год.")
        if end_date and end_date > max_date:
            self.add_error("end_date", "Дата окончания отпуска не может быть дальше чем на 1 год.")
        if start_date and end_date and end_date < start_date:
            self.add_error("end_date", "Дата окончания не может быть раньше даты начала.")
        if start_date and end_date and end_date >= start_date:
            duration = (end_date - start_date).days + 1
            if duration > MAX_VACATION_DAYS:
                self.add_error("end_date", "Продолжительность отпуска не может быть больше 60 календарных дней.")
        return cleaned
