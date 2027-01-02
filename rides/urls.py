from django.urls import path
from . import views 


urlpatterns = [
    path("new/", views.newrequest, name="ridereq"),
    path("requests/", views.myrequests, name="myrequests"),
]