from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.cache import never_cache

@login_required(login_url='login')
@never_cache
def homes(request):
    return render(request, 'registration/homes.html')

@never_cache
def signup(request):
    error={}
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        username = request.POST.get("username")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")

        if not fullname or not username or not password or not password2:
            error["field"] = "All fields are required"
            print("All fields are required")
        if password != password2:
            error["password"] = "Password does not match"
        if len(password) < 6:
            error["password"] = "Password must be at least 6 characters"
        if User.objects.filter(username=username).exists():
           error["username"] = "Username already exists"
        
        if not error:
            user = User.objects.create_user(username=username, password=password, first_name=fullname)
            return redirect('homes')

    return render(request, 'registration/signup.html', {"error": error})

@never_cache
def login_view(request):
    if request.user.is_authenticated:
        return redirect('homes')
    error = {}

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if not username or not password:
            error["field"] = "Both username and password are required."
            print("Both username and password are required.")
        else:
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('homes')  # replace 'homes' with your actual home route name
            else:
                error["invalid"] = "Invalid username or password."

    return render(request, 'registration/login.html', {"error": error})

def logout_view(request):
    logout(request)
    return redirect('login')
