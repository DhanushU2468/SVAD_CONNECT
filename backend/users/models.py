from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """
    Custom User model for SVAD Connect users (patients).
    """
    location = models.CharField(max_length=100, blank=True, null=True)
    is_patient = models.BooleanField(default=True)

    def __str__(self):
        return self.username

class Doctor(models.Model):
    """
    Doctor profile linked to User.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='doctor_profile')
    specialty = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    is_online = models.BooleanField(default=False)
    rating = models.FloatField(default=0.0)

    def __str__(self):
        return f"Dr. {self.user.get_full_name()} - {self.specialty}"
