from __future__ import annotations

from django import forms


class EmployeeImportForm(forms.Form):
    csv_file = forms.FileField(
        label="CSV-файл",
        help_text="Колонки: username, full_name, position, department, email, phone, hire_date, bio",
    )
