from django.contrib.auth.models import User
from django.db import models


class Course(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="courses"
    )
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["code"]

    def __str__(self):
        return f"{self.code} - {self.name}"