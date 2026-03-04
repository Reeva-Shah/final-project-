from django.urls import path,include
from .views import *
urlpatterns = [
        path("login/",login ,name="login"),
        path("dashboard/", dashboard, name="dashboard"),
        path('seminar/',seminar),
        path('logout/',logout,name="logout"),
        path('admin-list/',admin_list,name="admin-list"),
        path('add-admin/',add_admin,name="add_admin"),
        path('edit-admin/<int:admin_id>/',edit_admin,name="edit_admin"),
        path('delete-admin/<int:admin_id>/',delete_admin,name="delete_admin"),
        path('activate-admin/<int:admin_id>/',activate_admin,  name='activate_admin'),
        path('deactivate-admin/<int:admin_id>/', deactivate_admin, name='deactivate_admin'),
        path('view-admin/<int:admin_id>/', view_admin, name='view_admin'),
    ]
