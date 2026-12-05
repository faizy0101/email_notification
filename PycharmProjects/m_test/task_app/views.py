from django.contrib import messages, auth
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import task
from task_app import models
from task_app.forms import registration_form, TaskForm


# Create your views here.
from django import forms
from django.contrib.auth import get_user_model

User = get_user_model()


def register(request):
    if request.method == 'POST':
        form=registration_form(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Registration Successful')
            return redirect('login')
        return render(request,'registration.html',{'form':form})
    else:
        form=registration_form()
        return render(request,'registration.html',{'form':form})

def login(request):
    if request.method == 'POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user= auth.authenticate(username=username, password=password)
        if user is not None:
            auth.login(request,user)
            return redirect('task_list')
        messages.error(request,'Invalid username and/or password.')
    return render(request,'login.html')


@login_required
def task_list(request):
    tasks = models.task.objects.all()
    return render(request, 'task_list.html', {'tasks': tasks})

@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'task_form.html', {'form': form})


@login_required
def task_detail(request, pk):
    task_item = get_object_or_404(task, pk=pk)
    return render(request, 'task_detail.html', {'task': task_item})


@login_required
def task_update(request, pk):
    task_item = get_object_or_404(task, pk=pk)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task_item)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task_item)

    return render(request, 'task_form.html', {'form': form})


@login_required
def task_delete(request, pk):
    task_item = get_object_or_404(task, pk=pk)

    if request.method == 'POST':
        task_item.delete()
        return redirect('task_list')

    return render(request, 'task_confirm_delete.html', {'task': task})