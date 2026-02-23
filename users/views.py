from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm


# Home Page
def home(request):
    return render(request, 'home.html')


# Register View
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegisterForm()

    return render(request, 'register.html', {'form': form})


# Login View
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')


# Logout View
def user_logout(request):
    logout(request)
    return redirect('home')


# Dashboard
from products.models import Product
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    products = Product.objects.filter(manufacturer=request.user)

    return render(request, 'dashboard.html', {
        'role': request.user.role,
        'products': products
    })


