# Example: packages/admin.py

from django.contrib import admin
from .models import TravelPackage

admin.site.register(TravelPackage)