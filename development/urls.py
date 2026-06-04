from django.urls import path

from . import views

urlpatterns = [
    path("", views.development_index, name="development_index"),
    path("task/add/", views.task_create, name="development_task_create"),
]
