from django.urls import path
from .views import *
from rest_framework.routers import DefaultRouter
"""
router = DefaultRouter
router.register(r'trip', TripView, basename="trip")
router.register(r'Ch', TripView, basename="trip")
router.register(r'trip', TripView, basename="trip")
"""


urlpatterns = [
    path('trip/',TripView.as_view(), name="trips"),
    path('change/', ChangeView.as_view(), name="changee"),
    path('route/', RouteView.as_view(), ),
]
