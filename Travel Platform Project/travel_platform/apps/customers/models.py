from django.db import models
from apps.accounts.models import User

class CustomerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20)
    preferences = models.TextField()

    def __str__(self):
        return self.user.username