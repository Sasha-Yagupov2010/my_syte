from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import get_user_model
from .models import Requests


User = get_user_model()

class RegisterForm(UserCreationForm):
    """
    Форма регистрации нового пользователя.
    Расширяет стандартную UserCreationForm, добавляя email.
    """
    email = forms.EmailField(
        required=True,
        label='Email',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'example@mail.com'
        })
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Придумайте имя пользователя'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Добавляем CSS классы ко всем полям
        for field_name in self.fields:
            if field_name not in ['username', 'email']:
                self.fields[field_name].widget.attrs.update({
                    'class': 'form-control'
                })
    
    def clean_email(self):
        """Проверка уникальности email."""
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Этот email уже используется.')
        return email


class LoginForm(AuthenticationForm):
    """
    Форма входа пользователя.
    Можно кастомизировать, если нужно.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Добавляем CSS классы и placeholder'ы
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Имя пользователя или email'
        })
        self.fields['password'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Пароль'
        })


class RequestForm(forms.ModelForm):
    class Meta:
        model = Requests
        fields = ['author_name', 'phone', 'text']
        widgets = {
            'author_name': forms.TextInput(attrs={
                'class': 'form-control',
                'id': 'lead-name',
                'placeholder': 'Ваше имя',
                'required': True,
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'id': 'lead-phone',
                'placeholder': '+7 (___) ___-__-__',
                'required': True,
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'id': 'lead-comment',
                'rows': 3,
                'placeholder': 'Что везём (необязательно)',
            }),
        }
        labels = {
            'author_name': 'Имя',
            'phone': 'Телефон',
            'text': 'Что везём',
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if not phone:
            raise forms.ValidationError('Укажите телефон для связи')
        return phone

'''
class workpageForm(forms.ModelForm):
    class Meta:
        model = Requests
'''