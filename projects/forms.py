from django import forms
from .models import Project


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'description', 'link', 'start_date', 'end_date']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '예: Smart IoT Gateway'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 6, 'placeholder': '프로젝트의 목표, 주요 내용 등을 입력하세요.'}),
            'link': forms.URLInput(attrs={'class': 'form-control', 'placeholder': '예: https://github.com/MIoTLab/project'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
