from __future__ import annotations

from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.shortcuts import render

from .models import News


@login_required
def news_list(request):
    first_page = News.objects.select_related("author")[:6]
    return render(request, "news/list.html", {"initial_news": first_page})


@login_required
def news_feed_api(request):
    page_number = request.GET.get("page", 1)
    paginator = Paginator(News.objects.select_related("author"), 6)
    page = paginator.get_page(page_number)
    items = [
        {
            "title": item.title,
            "text": item.text,
            "category": item.get_category_display(),
            "published_at": item.published_at.strftime("%d.%m.%Y %H:%M"),
            "author": item.author.get_full_name() or item.author.username,
        }
        for item in page.object_list
    ]
    return JsonResponse({"items": items, "has_next": page.has_next(), "next_page": page.next_page_number() if page.has_next() else None})
