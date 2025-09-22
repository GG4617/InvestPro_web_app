from django import forms
from .models import UserProfile

class UserProfileForm(forms.ModelForm):
    profile_picture = forms.ImageField(
        required=False, 
        widget=forms.FileInput(attrs={
            'class': 'form-control-file'
        })
    )  # Handles profile picture upload

    class Meta:
        model = UserProfile
        fields = [
            'full_name',
            'phone_number',
            'preferred_currency',
            'monthly_income',
            'monthly_expenses',
            'savings',
            'previous_investments',
            'stock_name',
            'stock_quantity',
            'mutual_fund_name',
            'mutual_fund_quantity',
            'profile_picture',
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your phone number'
            }),
            'preferred_currency': forms.Select(attrs={
                'class': 'form-control',
                'onchange': 'updateCurrencySymbol()'  # JavaScript for currency symbol update
            }),
            'monthly_income': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your monthly income',
                'min': 0,
                'step': 0.01
            }),
            'monthly_expenses': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your monthly expenses',
                'min': 0,
                'step': 0.01
            }),
            'savings': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your total savings',
                'min': 0,
                'step': 0.01
            }),
            'previous_investments': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter details about previous investments (optional)',
                'rows': 3
            }),
            'stock_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter stock name'
            }),
            'stock_quantity': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter stock quantity',
                'min': 0
            }),
            'mutual_fund_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter mutual fund name'
            }),
            'mutual_fund_quantity': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter mutual fund quantity',
                'min': 0
            }),
        }
