from django.contrib import admin
from .models import Destination, Cab, RideRequest


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name']


@admin.register(Cab)
class CabAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'vehicle_number',
        'driver_name',
        'driver_phone',
        'destination',
        'timeslot',
        'date',
        'seats',
        'total_fare',
        'status',
    ]

    list_filter = [
        'destination',
        'timeslot',
        'date',
        'status',
    ]

    search_fields = [
        'vehicle_number',
        'driver_name',
        'driver_phone',
        'destination__name',
    ]

    ordering = ['date', 'timeslot']


@admin.register(RideRequest)
class RideRequestAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'student',
        'destination',
        'assigned_cab',
        'timeslot',
        'date',
        'status',
        'created',
    ]

    list_filter = [
        'destination',
        'timeslot',
        'date',
        'status',
    ]

    search_fields = [
        'student__user__username',
        'destination__name',
        'assigned_cab__vehicle_number',
    ]

    ordering = ['-created']
    readonly_fields = ['created']
    actions = ["cancel_waiting"]

    @admin.action(description="Cancel selected Waiting Requests")
    def cancel_waiting(self, request, queryset):
        count = queryset.filter(status=RideRequest.Status.WAITING).update(
            status=RideRequest.Status.CANCELLED
        )
        self.message_user(request, f"Cancelled {count} requests.")