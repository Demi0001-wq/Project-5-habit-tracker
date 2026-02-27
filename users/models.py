from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True, verbose_name='email')
    
    telegram_id = models.CharField(max_length=50, blank=True, null=True, verbose_name='Telegram ID')
    avatar = models.ImageField(upload_to='users/', blank=True, null=True, verbose_name='Avatar')
    phone = models.CharField(max_length=35, blank=True, null=True, verbose_name='Phone number')
    city = models.CharField(max_length=100, blank=True, null=True, verbose_name='City')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def __str__(self):
        return self.email
