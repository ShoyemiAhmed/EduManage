
from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # Dashboard
    path('', views.home, name='home'),

    # Student Management
    path('students/', views.students, name='students'),
    path('students/add/', views.add_student, name='add_student'),

    path(
        'students/<int:student_id>/',
        views.student_profile,
        name='student_profile'
    ),

    path(
        'students/<int:student_id>/edit/',
        views.edit_student,
        name='edit_student'
    ),

    path(
        'students/<int:student_id>/delete/',
        views.delete_student,
        name='delete_student'
    ),

    # Class Management
    path('classes/', views.classes, name='classes'),
    path('classes/add/', views.add_class, name='add_class'),

    path(
        'classes/<int:class_id>/edit/',
        views.edit_class,
        name='edit_class'
    ),

    path(
        'classes/<int:class_id>/delete/',
        views.delete_class,
        name='delete_class'
    ),

    path(
        'classes-arms/',
        views.class_arms,
        name='class_arms'
    ),
    path(
        'classes-arms/add/',
        views.add_arm,
        name='add_arm'
    ),
    path(
        'classes-arms/<int:arm_id>/edit/',
        views.edit_arm,
        name='edit_arm'
    ),

    path(
        'classes-arms/<int:arm_id>/delete/',
        views.delete_arm,
        name='delete_arm'
    ),
]
