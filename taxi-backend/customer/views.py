from django.shortcuts import render
from taxi.permissions import IsCustomer, BaseRolePermission, IsAdmin, RLSPermission
from rest_framework import generics, viewsets
from .models import *
from .serializers import CustomerSerializer
from rest_framework.permissions import IsAuthenticated



# Create your views here.

class CustomerView(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [RLSPermission]

    def get_queryset(self):
         qs = super().get_queryset()
         return RLSPermission().filter_queryset(self.request, qs, self)