# users/forms.py

from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
# 1. ИЗМЕНЕНИЕ: Импортируем вашу кастомную модель
from .models import CustomUser 

class SignUpForm(UserCreationForm):
    """
    Форма регистрации.
    Теперь она основана на CustomUser.
    """
    email = forms.EmailField(
        max_length=200,
        required=True, # (Рекомендую сделать email обязательным для вашего проекта)
        help_text='Обязательное поле.',
        widget=forms.EmailInput(attrs={'required': ''})
    )

    class Meta(UserCreationForm.Meta):
        """
        Мы наследуем Meta и меняем модель.
        """
        # 2. ИЗМЕНЕНИЕ: Указываем Django использовать вашу модель
        model = CustomUser
        # 3. ИЗМЕНЕНИЕ: 'email' теперь обязателен, 
        #    поэтому мы можем использовать стандартные поля AbstractUser
        fields = ('username', 'email') # (Пароли обрабатываются автоматически)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Добавляем 'required' для CSS
        self.fields['username'].widget.attrs.update({'required': ''})
        self.fields['email'].widget.attrs.update({'required': ''})
        self.fields['password1'].widget.attrs.update({'required': ''})
        self.fields['password2'].widget.attrs.update({'required': ''})
        
        self.fields['password1'].label = "Пароль"
        self.fields['password2'].label = "Повторите пароль"


class LoginForm(AuthenticationForm):
    """
    Форма входа.
    (Ее можно оставить как есть, она работает с 
    любой моделью пользователя, если 'username' является полем)
    """
    username = forms.CharField(
        label='Имя пользователя',
        widget=forms.TextInput(attrs={'required': ''})
    )
    
    password = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput(attrs={'required': ''})
    )