from django.urls import path,include
from .views import *
urlpatterns = [
    path('feedback/<int:seminar_id>/', feedback, name='feedback'),
]