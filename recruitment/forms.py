from django import forms
from .models import Candidate

class CandidateRegistrationForm(forms.ModelForm):
    class Meta:
        model = Candidate
        fields = [
            'full_name', 'email', 'phone_number', 'resume', 
            'job_role_applying_for', 'leetcode_url', 'github_url', 'linkedin_url'
        ]
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make URLs visually optional in HTML so we can handle validation smartly.
        self.fields['leetcode_url'].required = False
        self.fields['github_url'].required = False
        self.fields['linkedin_url'].required = False
        
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
            if field_name == 'job_role_applying_for':
                field.widget.attrs['class'] = 'form-select'
