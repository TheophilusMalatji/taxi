from django.urls import path, include
from rest_framework.routers import DefaultRouter


router = DefaultRouter()

urlpatterns = [
    path('users/', include('users.urls')),
    path('trip/', include('trip.urls')),
    path('customer/', include('customer.urls')),
    path('driver/', include('driver.urls')),
]
