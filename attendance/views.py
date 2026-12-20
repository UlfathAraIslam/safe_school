from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import render
from students.models import Student
from django.shortcuts import get_object_or_404, redirect
from .models import Attendance
from django.utils import timezone
from django.db.models import Count, OuterRef, Subquery, Prefetch
from notifications.models import Notification
from accounts.models import User
from django.contrib import messages
from accounts.forms import ParentRegistrationForm
from accounts.forms import TeacherRegistrationForm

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

@login_required
def school_admin_dashboard(request):
    print("Logged-in user:", request.user.username)
    print("User role:", request.user.role)

    if request.user.role != 'school_admin':
        raise PermissionDenied

    today = timezone.localdate()

    total_students = Student.objects.count()

    total_teachers = User.objects.filter(
        role='teacher'
    ).count()

    total_parents = User.objects.filter(
        role='parent'
    ).count()

    today_attendance = Attendance.objects.filter(
        recorded_at__date=today
    )

    arrived_today = today_attendance.filter(
        status='arrived'
    ).count()

    departed_today = today_attendance.filter(
        status='departed'
    ).count()

    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_parents': total_parents,
        'arrived_today': arrived_today,
        'departed_today': departed_today,
        'today': today,
    }

    return render(
        request,
        'attendance/school_admin_dashboard.html',
        context
    )

@login_required
def manage_students(request):

    if request.user.role != 'school_admin':
        raise PermissionDenied

    students = Student.objects.select_related(
        'parent'
    ).order_by('student_id')

    context = {
        'students': students,
    }

    return render(
        request,
        'attendance/manage_students.html',
        context
    )


@login_required
def manage_teachers(request):

    if request.user.role != 'school_admin':
        raise PermissionDenied

    teachers = User.objects.filter(
        role='teacher'
    ).order_by('username')

    context = {
        'teachers': teachers,
    }

    return render(
        request,
        'attendance/manage_teachers.html',
        context
    )


@login_required
def manage_parents(request):

    if request.user.role != 'school_admin':
        raise PermissionDenied

    parents = User.objects.filter(
        role='parent'
    ).order_by('username')

    context = {
        'parents': parents,
    }

    return render(
        request,
        'attendance/manage_parents.html',
        context
    )


@login_required
def manage_attendance(request):

    if request.user.role != 'school_admin':
        raise PermissionDenied

    attendance_records = Attendance.objects.select_related(
        'student',
        'student__parent',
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
        'attendance/manage_attendance.html',
        context
    )


@login_required
def attendance_reports(request):

    if request.user.role != 'school_admin':
        raise PermissionDenied

    today = timezone.localdate()

    total_students = Student.objects.count()

    today_records = Attendance.objects.filter(
        recorded_at__date=today
    )

    arrived_today = today_records.filter(
        status='arrived'
    ).count()

    departed_today = today_records.filter(
        status='departed'
    ).count()

    total_records = Attendance.objects.count()
    
    recent_records = Attendance.objects.select_related(
    'student',
    'recorded_by'
    ).order_by('-recorded_at')[:10]

    context = {
        'total_students': total_students,
        'arrived_today': arrived_today,
        'departed_today': departed_today,
        'total_records': total_records,
        'today': today,
        'recent_records': recent_records,
    }

    return render(
        request,
        'attendance/attendance_reports.html',
        context
    )

@login_required
def school_admin_settings(request):

    if request.user.role != 'school_admin':
        raise PermissionDenied

    context = {
        'admin': request.user,
    }

    return render(
        request,
        'attendance/school_admin_settings.html',
        context
    )

@login_required
def add_teacher(request):
    if request.user.role != 'school_admin':
        raise PermissionDenied

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')

        if not username or not email or not password:
            messages.error(request, 'All fields are required.')

        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')

        else:
            User.objects.create_user(
                username=username,
                email=email,
                password=password,
                role='teacher'
            )
            messages.success(request, 'Teacher account created successfully!')
            return redirect('manage_teachers')

    return redirect('manage_teachers')

@login_required
def register_parent(request):

    if request.user.role != 'school_admin':
        raise PermissionDenied

    if request.method == 'POST':
        form = ParentRegistrationForm(request.POST)

        if form.is_valid():
            parent = form.save()

            messages.success(
                request,
                f'Parent account for {parent.username} created successfully!'
            )

            return redirect('manage_parents')

    else:
        form = ParentRegistrationForm()

    return render(
        request,
        'attendance/register_parent.html',
        {'form': form}
    )


@login_required
def add_teacher(request):
    if request.user.role != 'school_admin':
        raise PermissionDenied

    if request.method == 'POST':
        form = TeacherRegistrationForm(request.POST)

        if form.is_valid():
            teacher = form.save()

            messages.success(
                request,
                f'Teacher account for {teacher.username} created successfully!'
            )

            return redirect('manage_teachers')

    else:
        form = TeacherRegistrationForm()

    return render(
        request,
        'attendance/add_teacher.html',
        {'form': form}
    )
