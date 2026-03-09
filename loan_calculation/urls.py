from django.urls import path
from . import views

urlpatterns = [
    path('', views.front, name="home"),
    path('index/', views.index, name="index"),
    path('success/<loan_id>', views.success, name="success"),
    path('tables/', views.tables, name="tables"),
    path('loans/', views.approved, name="approved"),
]
