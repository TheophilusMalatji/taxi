#trip/models.py
from django.db import models
from driver.models import Taxi, Driver
from django.core.validators import MinValueValidator
# Create your models here.

class Location(models.Model):
    city = models.CharField(max_length=100)
    province = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.city} {self.province}'
     


class Trip(models.Model):
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE)
    taxi = models.ForeignKey(Taxi, on_delete=models.CASCADE)
    start = models.ForeignKey(Location, on_delete=models.CASCADE, related_name="trips_from")
    end = models.ForeignKey(Location, on_delete=models.CASCADE, related_name="trips_to")
    seats = models.IntegerField(validators=[MinValueValidator(1)], null=True, blank=True)
    price = models.DecimalField(max_digits=5, decimal_places=2, default=20.00)
    
    def get_seats(self):
        if not self.seats:
            self.seats = self.taxi.seats
       
    
    def price_calculation(self):
        self.total_price = self.price * self.seats
     
    
    def save(self, *args, **kwargs):
        self.get_seats()
        self.price_calculation()
        

        super().save(*args, **kwargs)
    
    def __str__(self):
        return f'{self.start}-{self.end}R{self.price}'

class Change(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, null=True, blank=True)
    unit_price = models.DecimalField(max_digits=5, decimal_places=2, default=20.00)
    units = models.IntegerField()
    money = models.DecimalField(max_digits=6, decimal_places=2, default=50.00)
    change = models.DecimalField(max_digits=6, decimal_places=2, default=10.00)

    def get_unit_price(self):
        self.unit_price = self.trip.price

    def get_change(self):
        self.change = self.money - (self.units*self.unit_price)
    

    def save(self, *args, **kwargs):
        self.get_unit_price()
        self.get_change()
        
        super().save(*args, **kwargs)

class Route(models.Model):
    start = models.ForeignKey(Location, on_delete=models.CASCADE, related_name="routes_from")
    end = models.ForeignKey(Location, on_delete=models.CASCADE, related_name="routes_to")
    trips = models.ManyToManyField(Trip, related_name="routes")
    total_price = models.DecimalField(max_digits=6, decimal_places=2, default=240.00)
    total_stops = models.IntegerField(default=0)


    def get_total_price(self):
        trips = self.trips.all()
        self.total_price = sum(trip.price for trip in trips)
        self.total_stops = len(trips)


    def find_route(self):
        end = self.end
        start = self.start
        # Direct trip
        print(f"🔍 Searching route from {start.city} → {end.city}...")
        direct = Trip.objects.filter(start=start, end=end)
        if direct.exists():
            print(f"✅ Found direct trip: {direct.first()}")
            return [direct.first()]

        # One-stop connection
        for first_leg in Trip.objects.filter(start=start):
            second_leg_qs = Trip.objects.filter(start=first_leg.end, end=end)
            if second_leg_qs.exists():
                second_leg = second_leg_qs.first()
                print(f"🧩 Found connecting route: {first_leg} → {second_leg}")
                return [first_leg, second_leg]
        print("❌ No route found.")
        return None
    
    def save(self, *args, **kwargs):
        # First save to get a primary key (needed for M2M)
        super().save(*args, **kwargs)
        self.find_route()

        # Automatically find trips if none are set
        if not self.trips.exists():
            found_trips = self.find_route()
            if found_trips:
                self.trips.set(found_trips)
            else:
                print(f"⚠️ Could not find any trips for {self.start.city} → {self.end.city}")

        # Calculate total price and stops
        self.get_total_price()

        # Update total_price and total_stops
        super().save(update_fields=["total_price", "total_stops"])

    def __str__(self):
        if self.trips.exists():
            trips_str = " → ".join(
                [f"{trip.start.city}" for trip in self.trips.all()]
                + [self.end.city]
                )
            return f"{trips_str} | R{self.total_price} | Stops: {self.total_stops}"


    






