from django import forms
from .models import IssueReport

class IssueReportForm(forms.ModelForm):
    class Meta:
        model  = IssueReport
        fields = ['category', 'location', 'description', 'photo', 'phone']
        widgets = {
            'category': forms.Select(attrs={
                'class': 'form-select',
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Main Road, Zone 4, Galeshewe',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Briefly describe the problem (optional)',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '07xxxxxxxx (optional, for SMS updates)',
            }),
        }
        labels = {
            'category':    'Issue Type',
            'location':    '📍 Location',
            'description': '📝 Description (optional)',
            'photo':       '📷 Attach a photo (optional)',
            'phone':       '📞 Your phone number (optional)',
        }