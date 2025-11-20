from django.contrib import admin
from .models import Trip, Change, Location, Route

# Register your models here.
@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ('driver', 'taxi', 'start', 'end', 'price',)
    list_filter = ('driver', 'taxi', 'start', 'end')
    search_fields = ('driver__name', 'taxi__number_plate')
    

admin.site.register(Change)

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('city', 'province',)
    search_fields = ('city', 'province',)

@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ("start", "end", "total_price", "total_stops", "display_trips")
    readonly_fields = ('total_price','total_stops','trips',)


    def display_trips(self, obj):
        """Show trips for this route in a readable format."""
        return " → ".join([f"{trip.start.city}-{trip.end.city}" for trip in obj.trips.all()]) or "No trips"
    display_trips.short_description = "Trips"

    def save_model(self, request, obj, form, change):
        """Auto-populate trips and totals when saving in admin."""
        super().save_model(request, obj, form, change)

        if not obj.trips.exists():
            print(f"⚙️ [Admin] Auto-finding trips for {obj.start} → {obj.end}")
            found_trips = obj.find_route()
            if found_trips:
                obj.trips.set(found_trips)
                print(f"✅ [Admin] Found and linked {len(found_trips)} trip(s)")
            else:
                print(f"❌ [Admin] No route found for {obj.start} → {obj.end}")

        obj.get_total_price()
        obj.save(update_fields=["total_price", "total_stops"])
    