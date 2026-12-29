
from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
  # NEW ASSIGNEE INPUT
    new_assignee = forms.CharField(
        max_length=100,
        required=False,
        label='Add New Assignee',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter new team member name'
        })
    )

    class Meta:
        model = Task

        fields = [
            'title',
            'description',
            'new_assignee',
            'assignees',
            'category',
            'status',
            'priority',
            'due_date',
        ]

        widgets = {

            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter task title'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Describe your task',
                'rows': 4
            }),

            'assignees': forms.SelectMultiple(attrs={
                'class': 'form-select',
                'size': 4
            }),

            'category': forms.Select(attrs={
                'class': 'form-select'
            }),

            'status': forms.Select(attrs={
                'class': 'form-select'
            }),

            'priority': forms.Select(attrs={
                'class': 'form-select'
            }),

            'due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
