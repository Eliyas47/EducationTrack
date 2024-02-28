from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Students, User
import re


class StudentForm(forms.ModelForm):
    """Form for creating and editing student records."""
    
    class Meta:
        model = Students
        fields = ['student_number', 'first_name', 'last_name', 'email', 'field_of_study', 'gpa', 'status']
        labels = {
            'student_number': 'Student Number',
            'first_name': 'First Name',
            'last_name': 'Last Name',
            'email': 'Email Address',
            'field_of_study': 'Field of Study',
            'gpa': 'GPA (0.0 - 4.0)',
            'status': 'Student Status',
        }
        widgets = {
            'student_number': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter unique student number',
                'min': '1'
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter first name',
                'maxlength': '60'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter last name',
                'maxlength': '60'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'example@university.edu'
            }),
            'field_of_study': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Computer Science, Engineering',
                'maxlength': '50'
            }),
            'gpa': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '3.5',
                'step': '0.01',
                'min': '0.0',
                'max': '4.0'
            }),
            'status': forms.Select(attrs={
                'class': 'form-control',
            }),
        }

    def clean_gpa(self):
        """Validate GPA is within acceptable range."""
        gpa = self.cleaned_data.get('gpa')
        if gpa is not None:
            if not (0.0 <= gpa <= 4.0):
                raise forms.ValidationError('GPA must be between 0.0 and 4.0')
        return gpa

    def clean_first_name(self):
        """Validate first name contains only letters and spaces."""
        first_name = self.cleaned_data.get('first_name')
        if first_name and not re.match(r'^[a-zA-Z\s\'-]+$', first_name):
            raise forms.ValidationError('First name can only contain letters, spaces, hyphens, and apostrophes')
        return first_name

    def clean_last_name(self):
        """Validate last name contains only letters and spaces."""
        last_name = self.cleaned_data.get('last_name')
        if last_name and not re.match(r'^[a-zA-Z\s\'-]+$', last_name):
            raise forms.ValidationError('Last name can only contain letters, spaces, hyphens, and apostrophes')
        return last_name


class CustomUserCreationForm(UserCreationForm):
    """Custom user creation form with role selection."""
    
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Email address'
        })
    )
    role = forms.ChoiceField(
        choices=User.ROLE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'}),
        help_text='Select the user role'
    )

    class Meta:
        model = User
        fields = ('username', 'email', 'role', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Username'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})
        self.fields['password1'].help_text = 'Must contain at least 8 characters'
        self.fields['password2'].label = 'Confirm Password'

    def clean_email(self):
        """Ensure email is unique."""
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Email address is already registered')
        return email



