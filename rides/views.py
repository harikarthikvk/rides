from django.shortcuts import render,redirect,get_object_or_404
from .forms import NewRideRequestForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.db import IntegrityError
from .models import RideRequest,Destination
from django.contrib import messages

@login_required
def newrequest(request):
    if not hasattr(request.user, "student"):
        return redirect("complete_profile")
    if request.method == "POST":
        form = NewRideRequestForm(request.POST)
        if form.is_valid():
            try:
                ride = form.save(commit=False)
                ride.student = request.user.student
                ride.save()
                return redirect("myrequests")
            except IntegrityError as e:
                form.add_error("timeslot", "You already have a request for this slot.")

    else:
        form = NewRideRequestForm()
    return render(request, "rides/ridereq.html", {"form": form})

@login_required
def myrequests(request):
    if not hasattr(request.user, "student"):
        return redirect("complete_profile")
    rides = list(RideRequest.objects.filter(student=request.user.student) \
        .select_related("destination", "assigned_cab") \
        .order_by("-date"))

    for ride in rides:
        if ride.status == RideRequest.Status.WAITING:
            queue = RideRequest.objects.filter(
                destination=ride.destination,
                date=ride.date,
                timeslot=ride.timeslot,
                status=RideRequest.Status.WAITING
            ).order_by("student__admission_year", "created", "id")

            waiting_rides = list(queue)

            ride.total = len(waiting_rides)

            for position, queuedRide in enumerate(waiting_rides, start=1):
                if queuedRide.id == ride.id:
                    ride.position = position
                    break
    
    return render(request, "rides/myrequest.html", {"rides": rides})

@login_required
@require_POST
def cancelrequest(request, pk):
    if not hasattr(request.user, "student"):
        return redirect("complete_profile")
    ride = get_object_or_404(RideRequest, pk=pk, student=request.user.student)
    if ride.status == RideRequest.Status.WAITING:
        ride.status = RideRequest.Status.CANCELLED
        ride.save()
        messages.success(request, "Request cancelled successfully.")
    else:
        messages.error(request, "Request is not waiting.")
    return redirect("myrequests")

@login_required
def editrequest(request, pk):
    if not hasattr(request.user, "student"):
        return redirect("complete_profile")
    ride = get_object_or_404(RideRequest, pk=pk, student=request.user.student)
    if ride.status == RideRequest.Status.WAITING:
        if request.method == "POST":
                form = NewRideRequestForm(request.POST, instance=ride)
                if form.is_valid():
                    try:
                        form.save()
                        messages.success(request, "Request updated.")
                        return redirect("myrequests")
                    except IntegrityError:
                        form.add_error("timeslot", "You already have a request for this slot.")
        else:
            form = NewRideRequestForm(instance=ride)
        return render(request, "rides/ridereq.html", {"form": form})
    else:
        messages.error(request, "Request is not waiting.")
    return redirect("myrequests")
