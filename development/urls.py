from django.urls import path

from . import views

urlpatterns = [
    path("", views.development_index, name="development_index"),
    path("task/create/<int:plan_id>/", views.task_create, name="development_task_create"),
    path("task/<int:pk>/status/", views.task_status_update, name="development_task_status"),
]
