from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'due_date', 'priority']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'e.g. Finish client proposal'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Optional details...'}),
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=False)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
