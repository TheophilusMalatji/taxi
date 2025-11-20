from django.shortcuts import render
from .serializers import *
from rest_framework import generics, viewsets
from taxi.permissions import BaseRolePermission, IsTaxi
from rest_framework.permissions import AllowAny

# Create your views here.

class DriverView(viewsets.ModelViewSet):
    queryset = Driver.objects.all()
    serializer_class = DriverSerializer
    permission_classes = [BaseRolePermission]

class TaxiView(viewsets.ModelViewSet):
    queryset = Taxi.objects.all()
    serializer_class = TaxiSerializer
    permission_classes = [IsTaxi,BaseRolePermission]
