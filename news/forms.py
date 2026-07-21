from django import forms
from .models import News


class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = ['title']
        widgets = {
            'title': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': '예: MIoTLab, 2026 IoT 학회 Best Paper Award 수상'}),
        }
