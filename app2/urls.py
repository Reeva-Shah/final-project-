from django.urls import path,include
from .views import *
urlpatterns = [
            path("login/",login ,name="login"),
            path("dashboard/", dashboard, name="dashboard"),
            path('seminar/',seminar,name="seminar"),
            path('logout/',logout,name="logout"),
            path('admin_list/',admin_list,name="admin_list"),
            path('add_admin/',add_admin,name="add_admin"),
            path('edit_admin/<int:admin_id>/',edit_admin,name="edit_admin"),
            path('delete_admin/<int:admin_id>/',delete_admin,name="delete_admin"),
            path('activate_admin/<int:admin_id>/',activate_admin,  name='activate_admin'),
            path('deactivate_admin/<int:admin_id>/', deactivate_admin, name='deactivate_admin'),
            path('view_admin/<int:admin_id>/', view_admin, name='view_admin'),
            path('feedback_list/', feedback_list, name="feedback_list"),
            path('seminar_list/', seminar_list, name='seminar_list'),
            path('view_seminar/<int:id>/', view_seminar, name='view_seminar'),
           path('edit_seminar/<int:id>/', edit_seminar, name='edit_seminar'),
           path('delete_seminar/<int:id>/', delete_seminar, name='delete_seminar'),
]
