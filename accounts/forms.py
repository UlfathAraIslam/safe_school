
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class UserRegistrationForm(UserCreationForm):

    class Meta:
        model = User
        fields = ['username', 'email', 'phone']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Choose a username',
        })

        self.fields['email'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Enter your email address',
        })

        self.fields['phone'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Enter your phone number',
        })

        self.fields['password1'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Create a password',
        })

        self.fields['password2'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Confirm your password',
        })

class ParentRegistrationForm(UserCreationForm):

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'phone',
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-input',
            })

    def save(self, commit=True):
        user = super().save(commit=False)

        user.role = User.Role.PARENT

        if commit:
            user.save()

        return user


class TeacherRegistrationForm(UserCreationForm):

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'phone',
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-input'
            })

    def save(self, commit=True):
        teacher = super().save(commit=False)
        teacher.role = User.Role.TEACHER

        if commit:
            teacher.save()

        return teacher
