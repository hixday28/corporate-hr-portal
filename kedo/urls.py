from django.urls import path

from . import views

urlpatterns = [
    path("", views.kedo_index, name="kedo_index"),
    path("leave/new/", views.leave_create, name="leave_create"),
    path("leave/<int:pk>/", views.leave_detail, name="leave_detail"),
]
