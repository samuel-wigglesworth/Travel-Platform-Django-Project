from django.urls import path
from .views import revenue_report

urlpatterns = [
    path('revenue/', revenue_report),
]