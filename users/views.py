from django.shortcuts import render, redirect
from .forms import EmailForm 
from .models import Users
from .models import Profile

from django.contrib.auth.hashers import make_password,check_password

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def login_view(request):
    
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            profile, created = Profile.objects.get_or_create(user=user)

            if profile.is_company:
                return redirect("core:company_dashboard")
            else:
                return redirect("applications:dashboard")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "users/login.html")

from django.contrib.auth.models import User
from django.contrib import messages

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if not password1:
            messages.error(request, "Password is required.")
            return redirect("users:register")

        if len(password1) < 8:
            messages.error(request, "Password must be more than 7 characters.")
            return redirect("users:register")
        
        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return redirect("users:register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("users:register")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        if request.POST.get("is_company"):
            user.profile.is_company = True
            user.profile.save()

        messages.success(request, "Registration successful. Please login.")
        return redirect("users:login")

    return render(request, "users/register.html")

from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect("users:login")

from django.conf import settings


from django.contrib import messages
from django.core.mail import send_mail

def contact(request):
    return render(request, "users/contactus.html")

def send_email(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        send_mail(
            subject=f"Contact Form Message from {name}",
            message=message,
            from_email=email,
            recipient_list=["chhabrav505@gmail.com"],
            fail_silently=False,
        )

        messages.success(request, "Your message has been sent successfully!")
        return redirect("/")   

    return redirect("users:contact")  