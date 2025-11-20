#users/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    USER_TYPE_CHOICES = [
        ("taxi","Taxi"),
        ("customer", "customer"),
        ("admin", "Admin")

    ]
    user_type = models.CharField(choices=USER_TYPE_CHOICES, max_length=15)
    email = models.EmailField(max_length=50)

    def __str__(self):
        return f'{self.username} ({self.user_type})'

    
