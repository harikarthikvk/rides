from django.shortcuts import render,redirect
from .forms import NewRideRequestForm
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError

@login_required
def newrequest(request):
    if not hasattr(request.user, "student"):
        return redirect("complete_profile")
    if request.method == "POST":
        form = NewRideRequestForm(request.POST)
        if form.is_valid():
            try:
                ride = form.save(commit=False)
                ride.student = request.user
                ride.save()
                return redirect("home")
            except IntegrityError as e:
                form.add_error("timeslot", "You already have a request for this slot.")
                form.add_error("date", "You already have a request for this date.")

    else:
        form = NewRideRequestForm()
    return render(request, "rides/ridereq.html", {"form": form})