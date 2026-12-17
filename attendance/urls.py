from django.urls import path
from . import views

urlpatterns = [
    path(
        'teacher/',
        views.teacher_dashboard,
        name='teacher_dashboard'
    ),
    path(
        'record/<int:student_id>/<str:status>/',
        views.record_attendance,
        name='record_attendance'
    ),
]
