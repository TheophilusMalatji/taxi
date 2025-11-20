from django.urls import path
from .views import CustomerView
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register(r'customers', CustomerView, basename='customer')

urlpatterns = router.urls