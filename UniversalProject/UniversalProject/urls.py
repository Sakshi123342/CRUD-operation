
from django.contrib import admin
from django.urls import path
from UniversalApp import views

urlpatterns = [
    path('index/',views.index,name="index"),
    path('add_course/',views.add_course,name="add_course"),
    path('read_data/',views.read_data,name="read_data"),
    path('update_data/<int:id>/',views.update_data,name="update_data"),
    path('delete_data/<int:id>/',views.delete_data,name="delete_data"),
    path('admin/', admin.site.urls),
]
