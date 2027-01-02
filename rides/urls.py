from django.urls import path
from . import views 


urlpatterns = [
    path("new/", views.newrequest, name="ridereq"),
    path("requests/", views.myrequests, name="myrequests"),
    path("requests/<int:pk>/cancel/", views.cancelrequest, name="cancelrequest"),
    path("requests/<int:pk>/edit/", views.editrequest, name="editrequest"),
]