from django.contrib import admin
from .models import Pet


class PetAdmin(admin.ModelAdmin):
    list_display = ("name", "species", "breed", "age", "status", "owner_username")
    list_filter = ("status", "species", "breed")
    search_fields = ("name", "species", "breed", "owner__username")
    ordering = ("-age", "name")

    def owner_username(self, obj):
        return obj.owner.username

    owner_username.short_description = "Owner"


admin.site.register(Pet, PetAdmin)
