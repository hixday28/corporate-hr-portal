from django.urls import path

from . import views

urlpatterns = [
    path("", views.news_list, name="news_list"),
    path("api/feed/", views.news_feed_api, name="news_feed_api"),
]
