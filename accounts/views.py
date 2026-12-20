from django.shortcuts import render, redirect
from .forms import UserRegistrationForm
from django.contrib.auth.views import LoginView
from django.urls import reverse


def register_view(request):

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserRegistrationForm()

    return render(request, 'accounts/register.html', {
        'form': form
    })


class CustomLoginView(LoginView):

    template_name = 'accounts/login.html'

    def get_success_url(self):

        user = self.request.user

        if user.role == 'school_admin':
            return reverse('school_admin_dashboard')

        elif user.role == 'teacher':
            return reverse('teacher_dashboard')

        elif user.role == 'parent':
            return reverse('parent_dashboard')

        return reverse('login')