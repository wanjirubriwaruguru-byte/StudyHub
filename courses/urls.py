from django.urls import path

from . import views

urlpatterns = [
    path("", views.course_list, name="course_list"),
    path("add/", views.course_add, name="course_add"),
    path("<int:pk>/edit/", views.course_edit, name="course_edit"),
    path("<int:pk>/delete/", views.course_delete, name="course_delete"),
    path("assignments/", views.assignment_list, name="assignment_list"),
    path("assignments/add/", views.assignment_add, name="assignment_add"),
    path(
        "assignments/<int:pk>/edit/",
        views.assignment_edit,
        name="assignment_edit",
    ),
    path(
        "assignments/<int:pk>/toggle/",
        views.assignment_toggle,
        name="assignment_toggle",
    ),
    path(
        "assignments/<int:pk>/delete/",
        views.assignment_delete,
        name="assignment_delete",
    ),
]