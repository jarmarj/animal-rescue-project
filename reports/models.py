from django.db import models
from pets.models import Pet
from users.models import User
from pets.models import Location


class Reports(models.Model):
    STATUS_CHOICES = [
        ("lost", "Lost"),
        ("found", "Found"),
        ("reunited", "Reunited"),
    ]

    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name="listings")
    reporter = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="listings"
    )
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    description = models.TextField()
    location = models.CharField(max_length=255)
    date_reported = models.DateTimeField(auto_now_add=True)
    photo = models.ImageField(upload_to="listings/", blank=True, null=True)

    location = models.ForeignKey(Location, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.pet.name} - {self.status}"
