
from django import forms
from .models import Student
from accounts.models import User


class StudentRegistrationForm(forms.ModelForm):

    parent = forms.ModelChoiceField(
        queryset=User.objects.filter(role=User.Role.PARENT),
        empty_label="Select Parent"
    )

    class Meta:
        model = Student
        fields = [
            'parent',
            'first_name',
            'last_name',
            'student_id',
            'date_of_birth',
            'grade',
        ]

        widgets = {
            'date_of_birth': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }
