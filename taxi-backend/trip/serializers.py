from rest_framework import serializers
from .models import Trip,Change,Route


class TripSerialzer(serializers.ModelSerializer):
    class Meta:
        model = Trip
        fields = "__all__"

class RouteSerialzer(serializers.ModelSerializer):
    total_price = serializers.DecimalField(max_digits=6, decimal_places=2, read_only=True)
    total_stops = serializers.IntegerField(read_only=True)
    find_routes = serializers.SerializerMethodField()
    class Meta:
        model = Route
        fields = ['start', 'end','total_price', "total_stops", 'find_routes']
        
    def get_find_routes(self, obj):
        """
        Returns a human-readable summary of the found route,
        using the same logic as __str__().
        """
        # If the route has trips, mimic the __str__ output
        if obj.trips.exists():
            trips_str = " → ".join(
                [f"{trip.start.city}" for trip in obj.trips.all()] + [obj.end.city]
            )
            return f"{trips_str} | R{obj.total_price} | Stops: {obj.total_stops}"

        # Otherwise, try to find a route dynamically
        found_trips = obj.find_route()
        if found_trips:
            trips_str = " → ".join([f"{t.start.city}" for t in found_trips] + [obj.end.city])
            total_price = sum(t.price for t in found_trips)
            total_stops = len(found_trips)
            return f"{trips_str} | R{total_price} | Stops: {total_stops}"

        return "❌ No route found"    
        

class ChangeSerialzer(serializers.ModelSerializer):
    class Meta:
        model = Change
        fields = "__all__"