from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    preferred_currency = models.CharField(max_length=10, default='USD')
    monthly_income = models.DecimalField(max_digits=10, decimal_places=2)
    monthly_expenses = models.DecimalField(max_digits=10, decimal_places=2)
    savings = models.DecimalField(max_digits=10, decimal_places=2)
    previous_investments = models.TextField(blank=True, null=True)
    is_onboarding_complete = models.BooleanField(default=False)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)  
    stock_name = models.CharField(max_length=100, blank=True, null=True)
    stock_quantity = models.PositiveIntegerField(default=0)
    mutual_fund_name = models.CharField(max_length=100, blank=True, null=True)
    mutual_fund_quantity = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.user.username

    def get_currency_symbol(self):
        symbols = {
            'USD': '$',
            'EUR': '€',
            'GBP': '£',
            'INR': '₹',
            'JPY': '¥',
            # Add more currency symbols as needed
        }
        return symbols.get(self.preferred_currency, '$')  # Default to USD symbol if not found
