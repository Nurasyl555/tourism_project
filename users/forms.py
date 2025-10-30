# users/forms.py

from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
# Мы возвращаемся к стандартной, встроенной модели User
from django.contrib.auth.models import User

class SignUpForm(UserCreationForm):
    """
    Форма регистрации.
    Email ТЕПЕРЬ НЕ ОБЯЗАТЕЛЬНЫЙ.
    """
    # Мы переопределяем email, чтобы сделать его необязательным
    email = forms.EmailField(
        max_length=200,
        required=False, # <-- Вот ГЛАВНОЕ ИЗМЕНЕНИЕ
        help_text='Необязательное поле.',
        widget=forms.EmailInput(attrs={'required': ''}) # Мы оставляем required для CSS
    )

    class Meta(UserCreationForm.Meta):
        """
        Мы наследуем Meta от UserCreationForm и добавляем 'email'.
        """
        model = User
        fields = UserCreationForm.Meta.fields + ('email',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Добавляем 'required' для CSS (для username и паролей)
        self.fields['username'].widget.attrs.update({'required': ''})
        # self.fields['email'].widget.attrs.update({'required': ''}) # Убрали required для email
        self.fields['password1'].widget.attrs.update({'required': ''})
        self.fields['password2'].widget.attrs.update({'required': ''})
        
        self.fields['password1'].label = "Пароль"
        self.fields['password2'].label = "Повторите пароль"


class LoginForm(AuthenticationForm):
    """
    Форма входа.
    Теперь используем 'username' (Имя пользователя) для входа.
    """
    # Возвращаем стандартное поле 'username'
    username = forms.CharField(
        label='Имя пользователя', # <-- Изменено с 'Email'
        widget=forms.TextInput(attrs={'required': ''})
    )
    
    password = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput(attrs={'required': ''})
    )