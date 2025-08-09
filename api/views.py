from pets.models import Pet

# from django.shortcuts import render
# from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from .serializers.pet_serializer import PetSerializer


class PetModelViewSet(ModelViewSet):
    queryset = Pet.objects.all()
    permission_classes = [IsAuthenticated]
    serializer_class = PetSerializer
