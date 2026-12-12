from django.shortcuts import render
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Task
from django.utils.safestring import mark_safe
import logging
from django.contrib.auth.signals import user_login_failed
from django.dispatch import receiver

@login_required
def home(request):
    tasks = Task.objects.filter(user=request.user)
    # FLAW 2: Injection (XSS)
    # FIX: remove the loop below to use djangos automatic HTML escaping
    for task in tasks:
        task.title = mark_safe(task.title)
    return render(request, 'index.html', {'tasks': tasks})


@login_required
def add(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        if title:
            Task.objects.create(user=request.user, title=title)

    return redirect('/')

@login_required
def complete(request, id):
    if request.method == 'POST':
        # FLAW 1: Broken Access Control
        # FIX: check that the task belongs to the current user
        # task = get_object_or_404(Task, id=id, user=request.user)
        task = get_object_or_404(Task, id=id)
        task.completed = True
        task.save()

    return redirect('/')

@login_required
def delete(request, id):
    if request.method == 'POST':
        task = get_object_or_404(Task, id=id, user=request.user)
        task.delete()

    return redirect('/')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/accounts/login/')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})

# FLAW 5: Security logging and monitoring failures
# FIX: Log failed login attempts
#@receiver(user_login_failed)
#def log_failed_login(sender, credentials, request, **kwargs):
#     logging.warning('Failed login attempt')