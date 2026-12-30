from django.shortcuts import render,redirect
from .forms import StudentProfileForm
from django.contrib.auth.decorators import login_required

@login_required
def complete_profile(request):
    if hasattr(request.user, "student"):
        return redirect("home")
    if request.method == "POST":
        form = StudentProfileForm(request.POST)
        if form.is_valid():
            if not request.user.email[1:5].isdigit():
                form.add_error(None, "Your email does not look like a BITS student account")
            else:
                student = form.save(commit=False)
                student.user = request.user
                student.save()
                return redirect("home")
    else:
        form = StudentProfileForm()
    return render(request, "accounts/profile.html", {"form": form})

@login_required
def home(request):
    if not hasattr(request.user, "student"):
        return redirect("complete_profile")
    return render(request, "accounts/home.html")