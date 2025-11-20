#driver/models.py
from django.db import models
from users.models import User
from django.core.validators import MinValueValidator
# Create your models here.

class Driver(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=50, blank=True, null=True)
    number = models.CharField(max_length=10, blank=True, null=True, unique=True)

    def __str__(self):
        return f'{self.name} {self.number}'
    
class Taxi(models.Model):
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE)
    number_plate = models.CharField(max_length=8, unique=True)
    make = models.CharField(max_length=20, default='Toyota')
    model = models.CharField(max_length=20, default='Quantum')
    seats = models.IntegerField(validators=[MinValueValidator(1)])