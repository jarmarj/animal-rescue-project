from rest_framework.routers import DefaultRouter
from .views import PetModelViewSet

router = DefaultRouter()
router.register(r"pets", PetModelViewSet, basename="pet")
