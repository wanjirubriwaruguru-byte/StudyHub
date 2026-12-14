from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AssignmentForm, ClassSessionForm, CourseForm
from .models import Assignment, ClassSession, Course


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


@login_required
def assignment_list(request):
    assignments = Assignment.objects.filter(
        course__user=request.user
    ).select_related("course")
    return render(
        request, "courses/assignment_list.html", {"assignments": assignments}
    )


@login_required
def assignment_add(request):
    if request.method == "POST":
        form = AssignmentForm(request.POST, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Assignment added.")
            return redirect("assignment_list")
    else:
        form = AssignmentForm(user=request.user)
    return render(
        request,
        "courses/assignment_form.html",
        {"form": form, "title": "Add assignment"},
    )


@login_required
def assignment_edit(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk, course__user=request.user)
    if request.method == "POST":
        form = AssignmentForm(request.POST, instance=assignment, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Assignment updated.")
            return redirect("assignment_list")
    else:
        form = AssignmentForm(instance=assignment, user=request.user)
    return render(
        request,
        "courses/assignment_form.html",
        {"form": form, "title": "Edit assignment"},
    )


@login_required
def assignment_toggle(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk, course__user=request.user)
    if request.method == "POST":
        if assignment.status == "pending":
            assignment.status = "completed"
        else:
            assignment.status = "pending"
        assignment.save()
        messages.success(request, "Assignment status updated.")
    return redirect("assignment_list")


@login_required
def assignment_delete(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk, course__user=request.user)
    if request.method == "POST":
        assignment.delete()
        messages.success(request, "Assignment deleted.")
        return redirect("assignment_list")
    return render(
        request,
        "courses/assignment_confirm_delete.html",
        {"assignment": assignment},
    )


DAY_NAMES = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday",
]


@login_required
def timetable(request):
    sessions = ClassSession.objects.filter(
        course__user=request.user
    ).select_related("course")
    grouped = [
        (name, [s for s in sessions if s.day == i])
        for i, name in enumerate(DAY_NAMES)
    ]
    return render(request, "courses/timetable.html", {"grouped": grouped})


@login_required
def session_add(request):
    if request.method == "POST":
        form = ClassSessionForm(request.POST, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Class added to your timetable.")
            return redirect("timetable")
    else:
        form = ClassSessionForm(user=request.user)
    return render(
        request, "courses/session_form.html", {"form": form, "title": "Add class"}
    )


@login_required
def session_edit(request, pk):
    session = get_object_or_404(ClassSession, pk=pk, course__user=request.user)
    if request.method == "POST":
        form = ClassSessionForm(request.POST, instance=session, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Class updated.")
            return redirect("timetable")
    else:
        form = ClassSessionForm(instance=session, user=request.user)
    return render(
        request, "courses/session_form.html", {"form": form, "title": "Edit class"}
    )


@login_required
def session_delete(request, pk):
    session = get_object_or_404(ClassSession, pk=pk, course__user=request.user)
    if request.method == "POST":
        session.delete()
        messages.success(request, "Class removed.")
        return redirect("timetable")
    return render(request, "courses/session_confirm_delete.html", {"session": session})