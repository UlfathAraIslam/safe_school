
from django.db import models
from django.conf import settings
from students.models import Student


class Attendance(models.Model):

    class Status(models.TextChoices):
        ARRIVED = 'arrived', 'Arrived'
        DEPARTED = 'departed', 'Departed'

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='attendance_records'
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices
    )

    recorded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='recorded_attendance'
    )

    recorded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.status} - {self.recorded_at}"
