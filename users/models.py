from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    ROLE_CHOICES = [
        ("owner", "Owner"),  # Lost pet reporter
        ("rescuer", "Rescuer"),
        ("adopter", "Adopter"),
        ("shelter", "Shelter"),
    ]
    phone_number = models.CharField(max_length=20, blank=True)
    city = models.CharField(max_length=100, blank=True)
    profile_photo = models.ImageField(upload_to='profiles/', blank=True, null=True)
    bio = models.TextField(blank=True)

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='owner')

    def __str__(self):
        return f"{self.username} ({self.role})"
