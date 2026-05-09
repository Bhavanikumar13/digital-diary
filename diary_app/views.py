from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import DiaryEntry, Reminder
from .forms import UserRegistrationForm, DiaryEntryForm, ReminderForm
from django.db.models import Q
from datetime import datetime

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, 'Registration successful. Please log in.')
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'diary_app/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid username or password.')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'diary_app/login.html', {'form': form})

@login_required
def user_logout(request):
    logout(request)
    messages.info(request, 'You have successfully logged out.')
    return redirect('login')

@login_required
def dashboard(request):
    recent_entries = DiaryEntry.objects.filter(user=request.user).order_by('-created_date')[:5]
    upcoming_reminders = Reminder.objects.filter(user=request.user, status='Pending').order_by('reminder_date')[:5]
    return render(request, 'diary_app/dashboard.html', {
        'recent_entries': recent_entries,
        'upcoming_reminders': upcoming_reminders
    })

@login_required
def entry_list(request):
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')
    
    entries = DiaryEntry.objects.filter(user=request.user).order_by('-created_date')
    
    if query:
        entries = entries.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )
    if category:
        entries = entries.filter(category__icontains=category)
        
    return render(request, 'diary_app/entry_list.html', {'entries': entries, 'query': query, 'category': category})

@login_required
def entry_create(request):
    if request.method == 'POST':
        form = DiaryEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            messages.success(request, 'Diary entry added successfully.')
            return redirect('dashboard')
    else:
        form = DiaryEntryForm()
    return render(request, 'diary_app/entry_form.html', {'form': form})

@login_required
def entry_edit(request, pk):
    entry = get_object_or_404(DiaryEntry, pk=pk, user=request.user)
    if request.method == 'POST':
        form = DiaryEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, 'Diary entry updated successfully.')
            return redirect('dashboard')
    else:
        form = DiaryEntryForm(instance=entry)
    return render(request, 'diary_app/entry_form.html', {'form': form})

@login_required
def entry_delete(request, pk):
    entry = get_object_or_404(DiaryEntry, pk=pk, user=request.user)
    if request.method == 'POST':
        entry.delete()
        messages.success(request, 'Diary entry deleted successfully.')
        return redirect('dashboard')
    return render(request, 'diary_app/entry_confirm_delete.html', {'entry': entry})

@login_required
def reminder_create(request):
    if request.method == 'POST':
        form = ReminderForm(request.POST)
        if form.is_valid():
            reminder = form.save(commit=False)
            reminder.user = request.user
            reminder.save()
            messages.success(request, 'Reminder added successfully.')
            return redirect('dashboard')
    else:
        form = ReminderForm()
    return render(request, 'diary_app/reminder_form.html', {'form': form})

@login_required
def reminder_edit(request, pk):
    reminder = get_object_or_404(Reminder, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ReminderForm(request.POST, instance=reminder)
        if form.is_valid():
            form.save()
            messages.success(request, 'Reminder updated successfully.')
            return redirect('dashboard')
    else:
        form = ReminderForm(instance=reminder)
    return render(request, 'diary_app/reminder_form.html', {'form': form})

@login_required
def reminder_delete(request, pk):
    reminder = get_object_or_404(Reminder, pk=pk, user=request.user)
    if request.method == 'POST':
        reminder.delete()
        messages.success(request, 'Reminder deleted successfully.')
        return redirect('dashboard')
    return render(request, 'diary_app/reminder_confirm_delete.html', {'reminder': reminder})
