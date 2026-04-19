from django.db import models
from apps.accounts.models import User
from apps.packages.models import TravelPackage

class Trip(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    package = models.ForeignKey(TravelPackage, on_delete=models.CASCADE)
    start_date = models.DateField()
    custom_notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user} - {self.package}"