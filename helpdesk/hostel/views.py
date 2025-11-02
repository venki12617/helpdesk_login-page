from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .forms import SignUpForm
from .models import Profile

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            Profile.objects.create(
                user=user,
                phone=form.cleaned_data['phone'],
                role=form.cleaned_data['role']
            )
            messages.success(request, "Account created! Please log in.")
            return redirect('login')
    else:
        form = SignUpForm()
    return render(request, 'hostel/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            profile = Profile.objects.filter(user=user).first()
            if user.is_superuser or (profile and profile.role == 'admin'):
                return redirect('admin_dashboard')
            elif profile and profile.role == 'warden':
                return redirect('warden_dashboard')
            else:
                return redirect('student_dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'hostel/login.html')

def admin_dashboard(request):
    return render(request, 'hostel/admin_dashboard.html')

def warden_dashboard(request):
    return render(request, 'hostel/warden_dashboard.html')

def student_dashboard(request):
    return render(request, 'hostel/student_dashboard.html')