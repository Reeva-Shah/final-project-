from django.contrib import admin
from django.urls import path, include
from app1 import views as app1_views
from app2 import views as app2_views

urlpatterns = [
    path('', app1_views.root_redirect, name='root_redirect'),
    path('admin/', admin.site.urls),
    path('feedback/<int:seminar_id>/', app1_views.feedback, name='feedback'),
    path('', include('app2.urls')),

]