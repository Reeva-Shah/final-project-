from django.urls import path,include
from .views import *
urlpatterns = [
    path("login/",login ),
    path("dashboard/", dashboard, name="dashboard"),
    path('seminar/',seminar),
 ]
