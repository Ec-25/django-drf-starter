from django.urls import path

from apps.health import views

app_name = "health"

urlpatterns = [
    path("", views.health_check, name="health"),
    path("ready/", views.readiness_check, name="readiness"),
]
