from django.urls import path
from . import views

urlpatterns = [
    path("", views.home),
    path("upload/", views.upload_image),
    path("resize/", views.resize_image),
]
