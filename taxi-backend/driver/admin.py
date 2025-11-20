from django.contrib import admin
from .models import Driver, Taxi

# Register your models here.
@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ('name','number')
    search_fields = ('name','number',)

@admin.register(Taxi)
class TaxiAdmin(admin.ModelAdmin):
    list_display = ('make','model','number_plate', 'seats',)
    search_fields = ('number_plate',)