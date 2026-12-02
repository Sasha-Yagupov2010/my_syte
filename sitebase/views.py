from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login as auth_login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from .forms import *
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Requests


def index(request):
    if request.method == 'POST':
        form = RequestForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Заявка отправлена — перезвоним в течение 15 минут.')
            return redirect('index')  # PRG-паттерн: не даём F5 отправить дважды
        messages.error(request, 'Проверьте поля формы и попробуйте ещё раз.')
    else:
        form = RequestForm()

    return render(request, 'index.html', {'form': form})


def panel(request):
    context = {
        'requests': Requests.objects.all()
    }

    return render(request, 'worker_page.html',context)

def request_detail(request,pk):
    item = get_object_or_404(Requests, pk=pk)
    return render(request, 'request_detail.html', {'item': item})

def login_page(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)  # Используем кастомную форму
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                auth_login(request, user)
                return redirect('index')  # Перенаправляем на главную
        else:
            messages.error(request, 'Неверное имя пользователя или пароль')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

def registr_page(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)  # Автоматически логиним после регистрации
            return redirect('index')  # Перенаправляем на главную
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме')
    else:
        form = RegisterForm()
    return render(request, 'registr.html', {'form': form})
