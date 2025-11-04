# users/models.py

from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models
from django.utils.translation import gettext_lazy as _

# --- Модель Ролей ---
# Мы берем ее прямо из вашего tourism_db_setup.py
class Role(models.Model):
    role_id = models.AutoField(primary_key=True) # (AutoField - это автоинкремент)
    role_name = models.CharField(max_length=100, unique=True, null=False)

    def __str__(self):
        return self.role_name

# --- Обновленная CustomUser ---
class CustomUser(AbstractUser):
    
    # Мы добавляем связь 'многие-к-одному' с Ролями
    # 'on_delete=models.SET_NULL' означает, что если роль удалится, 
    # у пользователя просто будет 'role = null'
    role = models.ForeignKey(
        Role, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, # Разрешаем полю быть пустым в формах
        related_name="users"
    )

    # --- Исправления для 'related_name', которые у вас уже были (это правильно!) ---
    groups = models.ManyToManyField(
        Group,
        verbose_name=_('groups'),
        blank=True,
        help_text=_(
            'The groups this user belongs to. A user will get all permissions '
            'granted to each of their groups.'
        ),
        related_name="customuser_groups", 
        related_query_name="user",
    )
    user_permissions = models.ManyToManyField(
        Permission,
        verbose_name=_('user permissions'),
        blank=True,
        help_text=_('Specific permissions for this user.'),
        related_name="customuser_permissions",
        related_query_name="user",
    )

    def __str__(self):
        return self.username