from rest_framework import serializers
from .models import Taxi, Driver


class TaxiSerializer(serializers.ModelSerializer):
    queryset = Taxi.objects.all()
    model = Taxi
    fields = "__all__"

class DriverSerializer(serializers.ModelSerializer):
    queryset = Driver.objects.all()
    model = Driver
    fields = "__all__"