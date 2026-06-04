from __future__ import annotations

import csv
from datetime import date

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from employees.models import Employee


class Command(BaseCommand):
    help = "Импортирует сотрудников из CSV"

    def add_arguments(self, parser):
        parser.add_argument("path", help="Путь к CSV-файлу")

    def handle(self, *args, **options):
        created = 0
        with open(options["path"], encoding="utf-8-sig", newline="") as file:
            for row in csv.DictReader(file):
                username = row.get("username") or row["email"].split("@")[0]
                user, _ = User.objects.get_or_create(username=username, defaults={"email": row["email"]})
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
        self.stdout.write(self.style.SUCCESS(f"Импортировано сотрудников: {created}"))
