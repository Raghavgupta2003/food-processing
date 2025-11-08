from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import *

class CustomUserCreationForm(UserCreationForm):
    USER_TYPE_CHOICES = (
        ('admin', 'Administrator'),
        ('staff', 'Processing Staff'),
    )
    
    email = forms.EmailField(required=True)
    user_type = forms.ChoiceField(choices=USER_TYPE_CHOICES)
    phone_number = forms.CharField(max_length=15, required=False)
    department = forms.CharField(max_length=100, required=False)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'first_name', 'last_name')
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            UserProfile.objects.create(
                user=user,
                user_type=self.cleaned_data['user_type'],
                phone_number=self.cleaned_data['phone_number'],
                department=self.cleaned_data['department']
            )
        return user

class FoodItemForm(forms.ModelForm):
    class Meta:
        model = FoodItem
        fields = ['batch_id', 'name', 'category', 'description', 'quantity', 'production_date', 'expiry_date', 'assigned_staff']
        widgets = {
            'production_date': forms.DateInput(attrs={'type': 'date'}),
            'expiry_date': forms.DateInput(attrs={'type': 'date'}),
        }

class QualityCheckForm(forms.ModelForm):
    class Meta:
        model = QualityCheck
        fields = ['temperature', 'humidity', 'ph_level', 'notes']

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']