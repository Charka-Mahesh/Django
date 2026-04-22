from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model  = Task
        fields = ['title', 'description', 'priority', 'status', 'due_date']
        widgets = {
            'title'      : forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter task title'}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'rows': 4, 'placeholder': 'Optional description'}),
            'priority'   : forms.Select(attrs={'class': 'form-input'}),
            'status'     : forms.Select(attrs={'class': 'form-input'}),
            'due_date'   : forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
        }
