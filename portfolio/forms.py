from django import forms
from .models import Work, Project


class WorkForm(forms.ModelForm):
    class Meta:
        model = Work
        fields = ['title', 'category', 'description', 'image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'stack', 'description', 'link']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
