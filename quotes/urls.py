"""
URL configuration for quotes app.
"""

# from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path("<day>", views.days_week),
    path("monday", views.monday, name="monday"),
    path("tuesday", views.tuesday, name="tuesday"),
]
