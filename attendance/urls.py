from django.urls import path
from . import views

urlpatterns = [
    path(
        'teacher/',
        views.teacher_dashboard,
        name='teacher_dashboard'
    ),
    path('parent/',
         views.parent_dashboard,
         name='parent_dashboard'
    ),
    path(
        'record/<int:student_id>/<str:status>/',
        views.record_attendance,
        name='record_attendance'
    ),
    path(
        'parent/attendance-history/',
        views.attendance_history,
        name='attendance_history'
    ),
]
