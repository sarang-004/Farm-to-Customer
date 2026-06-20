from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('farm_app.urls')),  # Include app-level URLs
]
