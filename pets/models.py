from django.db import models
from django.urls import reverse
from users.models import User
from models import Location


class Pet(models.Model):
    STATUS_CHOICES = {
        ("lost", "Lost"),
        ("found", "Found"),
        ("reunited", "Reunited"),
    }

    name = models.CharField(max_length=100)
    age = models.IntegerField()
    species = models.CharField(max_length=100)
    breed = models.CharField(max_length=100)
    description = models.TextField("Description")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="Lost")
    created_at = models.DateField(auto_now=False, null=False)
    modified_at = models.DateField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="pets")

    last_known_location = models.ForeignKey(Location, on_delete=models.SET_NULL, null=True, blank=True)
    last_reported_status = models.ForeignKey(
        "Report",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="current_status",
    )

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        # set the url correctly, it was ai generated
        return reverse("Pet`_detail", kwargs={"pk": self.pk})


class Location(models.Model):
    latitude = models.FloatField()
    longitude = models.FloatField()
    popup_text = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Lat: {self.latitude}, Lng: {self.longitude}"
