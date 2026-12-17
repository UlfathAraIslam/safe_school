from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import render
from students.models import Student
from django.shortcuts import get_object_or_404, redirect

@login_required
def teacher_dashboard(request):

    if request.user.role != 'teacher':
        raise PermissionDenied
    
    students = Student.objects.prefetch_related(
    'attendance_records'
    ).all()

    return render(
        request,
        'attendance/teacher_dashboard.html',
        {'students': students}
    )


from .models import Attendance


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

    Attendance.objects.create(
        student=student,
        status=status,
        recorded_by=request.user
    )

    return redirect('teacher_dashboard')
