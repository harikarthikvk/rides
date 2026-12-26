from django.db import models
from accounts.models import Student
from django.core.validators import MinValueValidator, MaxValueValidator

class TimeSlot(models.IntegerChoices):
        EARLY = 0, "Early (12 AM - 6 AM)"
        MORNING = 1, "Morning (6 AM - 12 PM)"
        AFTERNOON = 2, "Afternoon (12 PM - 4 PM)"
        EVENING = 3, "Evening (4 PM - 9 PM)"
        NIGHT = 4, "Night (9 PM - 12 AM)"

class Destination(models.Model):
    name = models.CharField(max_length=100, unique=True)
    is_active = models.BooleanField(default=True)
    def __str__(self):
        return self.name

class Cab(models.Model):
    vehicle_number = models.CharField(max_length=10)
    driver_name = models.CharField(max_length=100)
    driver_phone = models.CharField(max_length=10)
    destination = models.ForeignKey(
        Destination,
        on_delete=models.CASCADE,
        related_name="cabs"
    )


    timeslot = models.IntegerField(choices=TimeSlot)
    date = models.DateField()
    seats = models.IntegerField(validators=[MinValueValidator(4), MaxValueValidator(8)], default=4)
    total_fare = models.PositiveIntegerField()
    class Status(models.IntegerChoices):
        OPEN = 0
        DISPATCHED = 1
    status = models.IntegerField(choices=Status, default=0)

    def __str__(self):
        return self.vehicle_number
    
class RideRequest(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="riderequests"
    )

    destination = models.ForeignKey(
        Destination,
        on_delete=models.PROTECT,
        related_name="riderequests"
    )

    assigned_cab = models.ForeignKey(
        Cab,
        on_delete=models.PROTECT,
        related_name="riderequests",
        null=True, blank=True
    )


    timeslot = models.IntegerField(choices=TimeSlot)
    date = models.DateField()
    created = models.DateTimeField(auto_now_add=True)
    class Status(models.IntegerChoices):
        WAITING = 0
        DEPARTED = 1
        CANCELLED = 2
    status = models.IntegerField(choices=Status, default= 0)

    def __str__(self):
        return self.student.user.username