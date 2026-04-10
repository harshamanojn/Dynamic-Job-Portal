from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import *
import re

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile

# Registration Form with Role Selection
class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=UserProfile.ROLE_CHOICES, required=True, widget=forms.Select(attrs={'class': 'form-control'}))

    class Meta:
        model = User
        fields = ['first_name', 'last_name','username', 'email', 'password1', 'password2', 'role']

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("This email is already in use.")
        return email


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = [
            'full_name', 'bio', 'resume', 'linkedin', 'github', 'website',
            'phone_number', 'location', 'skills', 'experience', 'education', 'profile_picture'
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'id': 'id_full_name'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'id': 'id_bio'}),
            'linkedin': forms.URLInput(attrs={'class': 'form-control', 'id': 'id_linkedin', 'placeholder': 'https://linkedin.com/in/username'}),
            'github': forms.URLInput(attrs={'class': 'form-control', 'id': 'id_github', 'placeholder': 'https://github.com/username'}),
            'website': forms.URLInput(attrs={'class': 'form-control', 'id': 'id_website', 'placeholder': 'https://example.com'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'id': 'id_phone_number'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'id': 'id_location'}),
            'skills': forms.Textarea(attrs={
                'class': 'form-control', 
                'rows': 3, 
                'id': 'id_skills', 
                'placeholder': 'Python, Django, JavaScript, React...',
                'help_text': 'Enter skills separated by commas'
            }),
            'experience': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'id': 'id_experience'}),
            'education': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'id': 'id_education'}),
            'resume': forms.ClearableFileInput(attrs={'class': 'form-control', 'id': 'id_resume'}),
            'profile_picture': forms.ClearableFileInput(attrs={'class': 'form-control', 'id': 'id_profile_picture'}),
        }
    
    def clean_linkedin(self):
        url = self.cleaned_data.get('linkedin')
        if url and not (url.startswith('http://') or url.startswith('https://')):
            url = 'https://' + url
        return url
    
    def clean_github(self):
        url = self.cleaned_data.get('github')
        if url and not (url.startswith('http://') or url.startswith('https://')):
            url = 'https://' + url
        return url
    
    def clean_website(self):
        url = self.cleaned_data.get('website')
        if url and not (url.startswith('http://') or url.startswith('https://')):
            url = 'https://' + url
        return url

    def clean_skills(self):
        """Ensure skills are properly formatted with commas"""
        skills = self.cleaned_data.get('skills')
        if skills:
            # Convert any whitespace-separated skills to comma-separated
            if ',' not in skills:
                skills = ', '.join([s.strip() for s in skills.split()])
        return skills
    
# Login Form
class UserLoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'}))

    def confirm_login_allowed(self, user):
        if not user.is_active:
            raise forms.ValidationError("This account is inactive.")
        

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'company', 'location', 'description', 'salary', 'job_type', 'logo']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter job title'}),
            'company': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter company name'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter job location'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter job description'}),
            'salary': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter salary in USD'}),
            'job_type': forms.Select(attrs={'class': 'form-select'}),
            'logo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
        
class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ['cover_letter', 'resume']
        widgets = {
            'cover_letter': forms.ClearableFileInput(attrs={'multiple': False}),
        }

