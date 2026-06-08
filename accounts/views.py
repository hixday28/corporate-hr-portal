from __future__ import annotations

import requests
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from news.models import News


def get_daily_quote() -> dict[str, str]:
    try:
        response = requests.get(settings.QUOTE_API_URL, timeout=3)
        response.raise_for_status()
        data = response.json()
        return {
            "text": data.get("content", "Развитие начинается с маленького шага."),
            "author": data.get("author", "HR Portal"),
        }
    except requests.RequestException:
        return {
            "text": "Команда сильнее, когда каждый понимает свою роль.",
            "author": "HR Portal",
        }


@login_required
def dashboard(request):
    employee = getattr(request.user, "employee_profile", None)
    if employee and employee.is_deleted:
        employee = None
    latest_news = News.objects.filter(is_deleted=False).select_related("author")[:3]
    cards = [
        ("Новости", "news_list", "Свежие объявления компании"),
        ("КЭДО", "kedo_index", "Заявления и кадровые документы"),
        ("Онбординг", "onboarding", "Первые шаги сотрудника"),
        ("Адресная книга", "employee_list", "Контакты коллег"),
        ("ИПР", "development_index", "План развития"),
    ]
    return render(
        request,
        "accounts/dashboard.html",
        {
            "employee": employee,
            "cards": cards,
            "latest_news": latest_news,
            "quote": get_daily_quote(),
        },
    )
