from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import DriverView, TaxiView

router = DefaultRouter()
router.register(r'driver',DriverView, basename="driver")
router.register(r'taxi',TaxiView, basename="taxi")

urlpatterns = router.urls

