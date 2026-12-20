
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import StudentRegistrationForm


@login_required
def add_student(request):
    if request.user.role != 'school_admin':
        raise PermissionDenied

    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            student = form.save()

            messages.success(
                request,
                f'{student.first_name} {student.last_name} added successfully!'
            )

            return redirect('manage_students')

    else:
        form = StudentRegistrationForm()

    return render(
        request,
        'students/add_student.html',
        {'form': form}
    )
