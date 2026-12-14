from django import forms
from django.utils import timezone

from .models import Assignment, ClassSession, Course


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["name", "code"]
        labels = {"name": "Course name", "code": "Course code"}


class AssignmentForm(forms.ModelForm):
    deadline = forms.DateTimeField(
        widget=forms.DateTimeInput(
            attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"
        ),
        input_formats=["%Y-%m-%dT%H:%M"],
    )

    class Meta:
        model = Assignment
        fields = ["title", "course", "deadline"]
        labels = {"title": "Assignment title"}

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user is not None:
            self.fields["course"].queryset = Course.objects.filter(user=user)

    def clean_deadline(self):
        deadline = self.cleaned_data["deadline"]
        if not self.instance.pk and deadline < timezone.now():
            raise forms.ValidationError("The deadline cannot be in the past.")
        return deadline


class ClassSessionForm(forms.ModelForm):
    class Meta:
        model = ClassSession
        fields = ["course", "day", "start_time", "end_time", "room"]
        widgets = {
            "start_time": forms.TimeInput(
                attrs={"type": "time"}, format="%H:%M"
            ),
            "end_time": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user is not None:
            self.fields["course"].queryset = Course.objects.filter(user=user)

    def clean(self):
        cleaned = super().clean()
        start = cleaned.get("start_time")
        end = cleaned.get("end_time")
        if start and end and end <= start:
            raise forms.ValidationError("End time must be after start time.")
        return cleaned