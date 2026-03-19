from django.contrib import admin
from django.urls import path, include
from app1 import views as app1_views
from app2 import views as app2_views

urlpatterns = [
    path('', app1_views.root_redirect, name='root_redirect'),  # Redirect root to latest seminar feedback
    path('admin/', admin.site.urls),
    path('feedback/<int:seminar_id>/', app1_views.feedback, name='feedback'),
    path('dashboard/', include('app2.urls')),  # Include all dashboard/admin/seminar URLs from app2
    # path('', include('app1.urls')),  # Include any other app1 URLs
]