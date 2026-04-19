# travel_platform/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('apps.accounts.urls')),
    path('packages/', include('apps.packages.urls')),
    path('planner/', include('apps.planner.urls')),
    path('customers/', include('apps.customers.urls')),
    path('payments/', include('apps.payments.urls')),
    path('reports/', include('apps.reports.urls')),
]