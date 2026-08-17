from django.contrib import admin
from django.urls import path
from app import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.student_list, name="student_list"),
    path("/add", views.student_add, name="student_add"),
    path("/edit/<int:pk>", views.student_edit, name="student_edit"),
    path("/delete/<int:pk>", views.student_delete, name="student_delete"),
]
