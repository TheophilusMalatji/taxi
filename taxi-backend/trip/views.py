from django.shortcuts import render
from rest_framework import generics
from .serializers import *
from rest_framework.permissions import IsAuthenticated
from .models import *
from taxi.permissions import TripPermission

# Create your views here.
class TripView(generics.ListCreateAPIView):
    queryset = Trip.objects.all()
    serializer_class = TripSerialzer
    permission_classes = [TripPermission]

class RouteView(generics.ListCreateAPIView):
    queryset = Route.objects.all()
    serializer_class = RouteSerialzer
    permission_classes = [IsAuthenticated]

class ChangeView(generics.CreateAPIView):
    queryset = Change.objects.all()
    serializer_class = ChangeSerialzer
    permission_classes = [IsAuthenticated]
