from django.urls import path
from . import views 
from accounts import views as view


urlpatterns = [
    path("", view.home, name="home"),
    path("profile/", view.complete_profile, name="complete_profile"),
    path("new/", views.newrequest, name="ridereq"),
]