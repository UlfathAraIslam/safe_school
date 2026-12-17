
from django.contrib import admin
from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'status',
        'recorded_by',
        'recorded_at',
    )

    list_filter = (
        'status',
        'recorded_at',
    )

    search_fields = (
        'student__first_name',
        'student__last_name',
        'student__student_id',
    )

    readonly_fields = ('recorded_at',)
