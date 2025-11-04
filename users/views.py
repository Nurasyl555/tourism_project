# users/views.py

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.views import View
from .forms import SignUpForm, LoginForm
from main.models import Attraction

def home(request):
    """Главная страница."""
    
    # 2. Получаем данные из БД
    # Мы используем .select_related(), чтобы Django "подтянул"
    # связанные регионы и категории одним запросом (это оптимизация)
    attractions_list = Attraction.objects.select_related('region', 'category').all()
    
    # 3. Создаем "контекст" (словарь) для передачи данных в шаблон
    context = {
        'attractions': attractions_list
    }
    
    # 4. Передаем context в render
    return render(request, 'home.html', context)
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