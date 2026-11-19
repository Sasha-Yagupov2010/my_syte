from django.db import models
from django.contrib.auth.models import User
from phonenumber_field.modelfields import PhoneNumberField

class Requests(models.Model):
    auth_name = models.CharField(User, on_delete=models.CASCADE, verbose_name='Автор')
    text = models.TextField(verbose_name='Описание')
    phone = PhoneNumberField(region="RU", blank=True, null=True)
    date = models.DateTimeField(auto_now_add=True)
    
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('in_progress', 'В работе'),
        ('done', 'Выполнена'),
    ]
    
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='new')

    def __str__(self):
        return f"Заявка от {self.auth_name} ({self.date}) - {self.status}"