from django.contrib import admin
from django.urls import path, include
from main_app import views  # Import your views

urlpatterns = [
    path("admin/", admin.site.urls),  # Django admin panel
    path("", include("main_app.urls")),  # Include your app's URLs
]
