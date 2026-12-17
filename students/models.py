
from django.db import models
from django.conf import settings


class Student(models.Model):

    parent = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='children'
    )

    first_name = models.CharField(max_length=100)

    last_name = models.CharField(max_length=100)

    student_id = models.CharField(
        max_length=20,
        unique=True
    )

    date_of_birth = models.DateField()

    grade = models.CharField(max_length=20)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_id})"
