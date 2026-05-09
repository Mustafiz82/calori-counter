from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from app_base.forms import *
from app_base.models import *
from datetime import date
from django.db.models import Sum

def home_page(request):
    return render(request, 'home_page.html')

def register_page(request):

    if request.method == "POST":
        form_data = RegisterForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect('login_page')
    
    form = RegisterForm()
    context = {
        'form': form,
        'heading': 'Register User',
        'action': 'Register'
    }
    return render(request, 'base-auth.html', context)

def login_page(request):

    if request.method == "POST":
        form_data = LoginForm(request, request.POST)
        if form_data.is_valid():
            user = form_data.get_user()
            login(request, user)
            return redirect('profile_page')
    form = LoginForm()
    context = {
        'form': form,
        'heading': 'Login User',
        'action': 'Login'
    }
    return render(request, 'base-auth.html', context)

@login_required
def profile_page(request):
    return render(request, 'profile_page.html')

@login_required
def logout_page(request):
    logout(request)
    return redirect('login_page')

@login_required
def update_profile_page(request):

    try:
        profile = request.user.profile
    except ProfileModel.DoesNotExist:
        profile = None

    if request.method == "POST":
        form_data = ProfileForm(request.POST, instance = profile)
        if form_data.is_valid():
            form_data = form_data.save(commit=False)
            form_data.user = request.user
            form_data.total_consumed_today = 0
            w = form_data.weight or 0
            h = form_data.height or 0
            a = form_data.age or 0
            # for male 66.47+(13.75 x weight in kg) + (5.003 x height in cm) - (6.755 x age in years)
            # for female 655.1+(9.563 x weight in kg)+(1.850 x height in cm) - (4.676 x age in years) 
            if form_data.gender == 'male':
                form_data.bmr = 66.47+(13.75*w)+(50.003*h)-(6.755*a)
            else:
                form_data.bmr = 655.1+(9.563*w)+(1.850*h)-(4.676*a)
            form_data.save()
            return redirect('profile_page')
    
    form = ProfileForm(instance = profile)
    context = {
        'form': form,
        'heading': 'Profile Info',
        'action': 'Update Profile'
    }
    return render(request, 'base-form.html', context)

@login_required
def dashboard_page(request):
    consumptions = TrackCalorieModel.objects.filter(user = request.user, date=date.today())
    total = consumptions.aggregate(total = Sum('calorie_consumed'))['total'] or 0
    
    profile = ProfileModel.objects.get(user=request.user)
    profile.total_consumed_today = total
    profile.save()

    TrackCalorieModel.objects.filter(user=request.user, date=date.today()).update(
        total_consumed_today = total
    )

    context = {
        'consumptions': consumptions,
        'total': total, 
    }
    return render(request, 'dashboard_page.html', context)


@login_required
def calorie_input_page(request):

    if request.method == "POST":
        form_data = TrackCalorieForm(request.POST)
        if form_data.is_valid():
            form_data = form_data.save(commit=False)
            form_data.user = request.user
            form_data.save()
            return redirect('dashboard_page')
    form = TrackCalorieForm()
    context = {
        'form': form,
        'heading': 'Calorie Input',
        'action': 'calculate'
    }
    return render(request, 'base-form.html', context)