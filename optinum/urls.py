from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("", include("loan_calculation.urls")),
    path('admin/', admin.site.urls),
]
