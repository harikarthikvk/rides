from django import forms
from .models import RideRequest, Destination
from django.utils import timezone

class NewRideRequestForm(forms.ModelForm):
    class Meta:
        model = RideRequest
        fields = ["destination", "timeslot", "date"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["destination"].queryset = Destination.objects.filter(
            is_active=True
        )
    def clean_date(self):
        date = self.cleaned_data.get("date")

        if date and date < timezone.localdate():
            raise forms.ValidationError("Date cannot be in the past.")

        return date