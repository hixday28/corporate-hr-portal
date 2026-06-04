from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def onboarding_index(request):
    steps = [
        "Получить пропуск и доступ к корпоративной почте.",
        "Познакомиться с руководителем и командой.",
        "Заполнить профиль в HR-портале.",
        "Изучить правила информационной безопасности.",
        "Согласовать индивидуальный план развития.",
    ]
    return render(request, "onboarding/index.html", {"steps": steps})
