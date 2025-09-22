from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from .forms import UserProfileForm
from .models import UserProfile
from django.contrib import messages
from django.contrib.auth.decorators import login_required


# Base view
def base(request):
    return render(request, "base.html")


# Signup view
def Signup(request):
    if request.user.is_authenticated:
        return redirect('Dashboard')
    else:
        if request.method == "POST":
            un = request.POST.get("un")
            pw1 = request.POST.get("pw1")
            pw2 = request.POST.get("pw2")
            
            if pw1 == pw2:
                try:
                    User.objects.get(username=un)
                    messages.error(request, "User with this username already exists.")
                except User.DoesNotExist:
                    usr = User.objects.create_user(username=un, password=pw1)
                    usr.save()
                    login(request, usr)
                    return redirect('complete_profile')  # Redirect to profile completion after signup
            else:
                messages.error(request, "Passwords did not match. Please try again.")
                
        return render(request, "Signup.html")


def Login(request):
    if request.user.is_authenticated:
        # Check if the user has completed their profile
        user_profile = UserProfile.objects.get(user=request.user)
        if user_profile.is_onboarding_complete:
            return redirect("Dashboard")
        else:
            return redirect("complete_profile")
    
    if request.method == "POST":
        un = request.POST.get("un")
        pw = request.POST.get("pw")
        
        usr = authenticate(username=un, password=pw)
        
        if usr is None:
            messages.error(request, "Invalid username or password. Please try again.")
            return render(request, "Login.html")
        
        login(request, usr)
        
        # Check if the profile is complete after login
        try:
            user_profile = UserProfile.objects.get(user=usr)
            if not user_profile.is_onboarding_complete:
                # If profile is not complete, redirect to complete profile page
                return redirect("complete_profile")
        except UserProfile.DoesNotExist:
            # If no profile exists, redirect to complete profile page to fill details
            return redirect("complete_profile")
        
        return redirect("Dashboard")
    
    return render(request, "Login.html")



# Logout view
def Logout(request):
    logout(request)
    return redirect("Login")


def complete_profile(request):
    try:
        user_profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        user_profile = UserProfile(user=request.user)  # Create a new UserProfile if it doesn't exist

    if request.method == "POST":
        form = UserProfileForm(request.POST, request.FILES, instance=user_profile)
        
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.is_onboarding_complete = True
            profile.save()
            print("Profile completed, redirecting to Dashboard...")
            return redirect("Dashboard")
        else:
            # Log the form errors for debugging
            print("Form is not valid")
            print(form.errors)  # Print the errors in the form
    else:
        form = UserProfileForm(instance=user_profile)

    return render(request, "complete_profile.html", {'form': form})


# Dashboard view
@login_required(login_url='Login')  # Redirect to 'Login' URL if not logged in
def Dashboard(request):
    user_profile = get_object_or_404(UserProfile, user=request.user)

    # Assuming your UserProfile model has fields for investments
    context = {
        'monthly_income': user_profile.monthly_income,
        'monthly_expenses': user_profile.monthly_expenses,
        'savings': user_profile.savings,
        'currency_symbol': user_profile.get_currency_symbol(),
        'full_name': user_profile.full_name,
        'profile_picture': user_profile.profile_picture,  # Pass the profile picture to the template
        'stock_name': user_profile.stock_name,
        'stock_quantity': user_profile.stock_quantity,
        'mutual_fund_name': user_profile.mutual_fund_name,
        'mutual_fund_quantity': user_profile.mutual_fund_quantity,
            }
    
    return render(request, 'dashboard.html', context)

# Chatbot view
def Chatbot(request):
    return render(request, "Chatbot.html")
