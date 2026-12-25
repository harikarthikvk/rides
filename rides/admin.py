from django.contrib import admin
from .models import Destination, Cab, RideRequest
# Register your models here.

admin.site.register(Destination)
admin.site.register(Cab)
admin.site.register(RideRequest)