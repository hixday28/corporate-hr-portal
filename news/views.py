from __future__ import annotations

from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.shortcuts import render

from .models import News

DEFAULT_PAGE_SIZE = 6
MAX_PAGE_SIZE = 20


def parse_positive_int(value, default: int) -> int:
    try:
        number = int(value)
    except (TypeError, ValueError):
        return default
    return number if number > 0 else default


@login_required
def news_list(request):
    first_page = News.objects.filter(is_deleted=False).select_related("author")[:6]
    return render(request, "news/list.html", {"initial_news": first_page})


@login_required
def news_feed_api(request):
    page_number = parse_positive_int(request.GET.get("page"), 1)
    page_size = min(parse_positive_int(request.GET.get("page_size"), DEFAULT_PAGE_SIZE), MAX_PAGE_SIZE)
    paginator = Paginator(News.objects.filter(is_deleted=False).select_related("author"), page_size)

    if page_number > paginator.num_pages and paginator.num_pages:
        return JsonResponse(
            {
                "items": [],
                "current_page": page_number,
                "total_pages": paginator.num_pages,
                "total_items": paginator.count,
                "page_size": page_size,
                "has_next": False,
                "has_previous": True,
                "next_page": None,
                "previous_page": paginator.num_pages,
            }
        )

    page = paginator.get_page(page_number)
    items = [
        {
            "title": item.title,
            "text": item.text,
            "category": item.get_category_display(),
            "published_at": item.published_at.strftime("%d.%m.%Y %H:%M"),
            "author": (item.author.get_full_name() or item.author.username) if item.author else "Система",
        }
        for item in page.object_list
    ]
    return JsonResponse(
        {
            "items": items,
            "current_page": page.number,
            "total_pages": paginator.num_pages,
            "total_items": paginator.count,
            "page_size": page_size,
            "has_next": page.has_next(),
            "has_previous": page.has_previous(),
            "next_page": page.next_page_number() if page.has_next() else None,
            "previous_page": page.previous_page_number() if page.has_previous() else None,
        }
    )
