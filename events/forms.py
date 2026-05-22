from django import forms
from django.core.exceptions import ValidationError
from .models import EventRegistration

class EventRegistrationForm(forms.ModelForm):
    class Meta:
        model = EventRegistration
        fields = ['full_name', 'email', 'age', 'password']

    # Custom Validation for Full Name
    def clean_full_name(self):
        full_name = self.cleaned_data['full_name']
        if len(full_name) < 5:
            raise ValidationError("Full name must be at least 5 characters long.")
        return full_name

    # Custom Validation for Email
    def clean_email(self):
        email = self.cleaned_data['email']
        if not email.endswith('@gmail.com'):
            raise ValidationError("Email must end with @gmail.com")
        return email

    # Custom Validation for Age
    def clean_age(self):
        age = self.cleaned_data['age']
        if age < 18:
            raise ValidationError("You must be 18 years or older to register.")
        return age

    # Custom Validation for Password
    def clean_password(self):
        password = self.cleaned_data['password']
        if len(password) < 8:
            raise ValidationError("Password must be at least 8 characters long.")
        return password