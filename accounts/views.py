from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.utils import timezone

from courses.models import Assignment, ClassSession
from .forms import RegisterForm


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            User.objects.create_user(
                username=form.cleaned_data["email"],
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"],
                first_name=form.cleaned_data["name"],
            )
            messages.success(request, "Account created. Please log in.")
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "accounts/register.html", {"form": form})


@login_required
def home(request):
    now = timezone.localtime()
    upcoming = (
        Assignment.objects.filter(course__user=request.user, status="pending")
        .select_related("course")
        .order_by("deadline")[:5]
    )
    today_classes = ClassSession.objects.filter(
        course__user=request.user, day=now.weekday()
    ).select_related("course")
    return render(
        request,
        "accounts/home.html",
        {"upcoming": upcoming, "today_classes": today_classes, "now": now},
    )