from django import forms
from .models import Member


class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['name', 'en_name', 'email', 'profile_image', 'history', 'personal_website', 'research_interests', 'projects', 'awards']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '예: 홍길동'}),
            'en_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '예: Gildong Hong'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': '예: member@miotlab.org'}),
            'profile_image': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'history': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': '["item1", "item2", ...]'}),
            'personal_website': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': '["url1", "url2", ...]'}),
            'research_interests': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': '["interest1", "interest2", ...]'}),
            'projects': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': '["project1", "project2", ...]'}),
            'awards': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': '["award1", "award2", ...]'}),
        }
