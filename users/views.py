# users/views.py

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.views import View
from .forms import SignUpForm, LoginForm

def home(request):
    """Главная страница."""
    return render(request, 'home.html')

class SignUpView(View):
    """Представление для регистрации."""
    def get(self, request):
        form = SignUpForm()
        return render(request, 'signup.html', {'form': form})

    def post(self, request):
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
        return render(request, 'signup.html', {'form': form})

class LoginView(View):
    """Представление для входа."""
    def get(self, request):
        form = LoginForm()
        return render(request, 'login.html', {'form': form})

    def post(self, request):
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
        return render(request, 'login.html', {'form': form})

def logout_view(request):
    """Представление для выхода."""
    logout(request)
    return redirect('home')