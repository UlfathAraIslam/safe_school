from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import render
from students.models import Student
from django.shortcuts import get_object_or_404, redirect
from .models import Attendance
from django.utils import timezone
from django.db.models import Count, OuterRef, Subquery, Prefetch
from notifications.models import Notification

@login_required
def teacher_dashboard(request):
    if request.user.role != 'teacher':
        raise PermissionDenied

    today = timezone.localdate()

    latest_status = Attendance.objects.filter(
        student=OuterRef('pk'),
        recorded_at__date=today
    ).order_by(
        '-recorded_at',
        '-id'
    ).values('status')[:1]

    students = Student.objects.prefetch_related(
        'attendance_records'
    ).annotate(
        latest_status_today=Subquery(latest_status)
    )

    total_students = students.count()

    arrived_today = students.filter(
        latest_status_today='arrived'
    ).count()

    departed_today = students.filter(
        latest_status_today='departed'
    ).count()

    context = {
        'students': students,
        'total_students': total_students,
        'arrived_today': arrived_today,
        'departed_today': departed_today,
    }

    return render(
        request,
        'attendance/teacher_dashboard.html',
        context
    )

@login_required
def record_attendance(request, student_id, status):

    if request.user.role != 'teacher':
        raise PermissionDenied

    if request.method != 'POST':
        raise PermissionDenied

    if status not in ['arrived', 'departed']:
        raise PermissionDenied

    student = get_object_or_404(Student, id=student_id)
    latest_attendance = student.attendance_records.last()

    if latest_attendance and latest_attendance.status == status:
        return redirect('teacher_dashboard')

    attendance = Attendance.objects.create(
    student=student,
    status=status,
    recorded_by=request.user
)
    Notification.objects.create(
        parent=student.parent,
        student=student,
        attendance=attendance,
        message=f"{student.first_name} {status} school."
    )

    return redirect('teacher_dashboard')

@login_required
def parent_dashboard(request):
    if request.user.role != 'parent':
        raise PermissionDenied

    today = timezone.localdate()

    students = Student.objects.filter(
        parent=request.user
    ).prefetch_related(
        Prefetch(
            'attendance_records',
            queryset=Attendance.objects.filter(
                recorded_at__date=today
            ).order_by('-recorded_at', '-id'),
            to_attr='today_attendance_records'
        )
    )
    
    notifications = request.user.notifications.select_related(
        'student',
        'attendance'
    ).order_by('-created_at')[:10]

    unread_count = request.user.notifications.filter(
        is_read=False
    ).count()

    context = {
        'students': students,
        'notifications': notifications,
        'unread_count': unread_count,
    }

    return render(
        request,
        'attendance/parent_dashboard.html',
        context
    )

@login_required
def attendance_history(request):
    if request.user.role != 'parent':
        raise PermissionDenied

    attendance_records = Attendance.objects.filter(
        student__parent=request.user
    ).select_related(
        'student',
        'recorded_by'
    ).order_by(
        '-recorded_at',
        '-id'
    )

    context = {
        'attendance_records': attendance_records,
    }

    return render(
        request,
        'attendance/attendance_history.html',
        context
    )