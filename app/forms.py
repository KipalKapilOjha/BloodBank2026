from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import BloodRequest, Donor

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=100)
    
    class Meta:
        model = User
        fields = ('first_name', 'email', 'password1', 'password2')


class BloodRequestForm(forms.ModelForm):
    class Meta:
        model = BloodRequest
        fields = ['blood_group', 'units', 'city', 'reason']
        widgets = {
            'blood_group': forms.Select(attrs={'class': 'input'}),
            'units': forms.NumberInput(attrs={'class': 'input', 'min': '1', 'max': '10'}),
            'city': forms.Select(attrs={'class': 'input'}),
            'reason': forms.Textarea(attrs={'class': 'input', 'rows': 4}),
        }


class DonorForm(forms.ModelForm):
    class Meta:
        model = Donor
        fields = ['blood_group', 'phone', 'address']
        widgets = {
            'blood_group': forms.Select(attrs={'class': 'input'}),
            'phone': forms.TextInput(attrs={'class': 'input', 'placeholder': '+91...'}),
            'address': forms.Textarea(attrs={'class': 'input', 'rows': 4}),
        }


class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
