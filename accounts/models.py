from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):

    class Role(models.TextChoices):
        PARENT = 'parent', 'Parent'
        TEACHER = 'teacher', 'Teacher'
        SCHOOL_ADMIN = 'school_admin', 'School Admin'

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.PARENT
    )

    phone = models.CharField(
        max_length=20,
        blank=True
    )

    def __str__(self):
        return f"{self.username} - {self.role}"