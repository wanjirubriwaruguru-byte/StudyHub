from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CourseForm
from .models import Course


@login_required
def course_list(request):
    courses = Course.objects.filter(user=request.user)
    return render(request, "courses/course_list.html", {"courses": courses})


@login_required
def course_add(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save(commit=False)
            course.user = request.user
            course.save()
            messages.success(request, "Course added.")
            return redirect("course_list")
    else:
        form = CourseForm()
    return render(
        request, "courses/course_form.html", {"form": form, "title": "Add course"}
    )


@login_required
def course_edit(request, pk):
    course = get_object_or_404(Course, pk=pk, user=request.user)
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, "Course updated.")
            return redirect("course_list")
    else:
        form = CourseForm(instance=course)
    return render(
        request, "courses/course_form.html", {"form": form, "title": "Edit course"}
    )


@login_required
def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk, user=request.user)
    if request.method == "POST":
        course.delete()
        messages.success(request, "Course deleted.")
        return redirect("course_list")
    return render(request, "courses/course_confirm_delete.html", {"course": course})