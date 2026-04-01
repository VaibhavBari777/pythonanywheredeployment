from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import LoginForm, SignupForm

def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            print(f"✅ User created: {user.username}")   # debug line
            login(request, user)
            return redirect('dashboard')
        else:
            print(f"❌ Signup errors: {form.errors}")    # debug line
    else:
        form = SignupForm()
    return render(request, 'modelform/signup.html', {'form': form})

def login_view(request):
    error = None
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            print(f"Trying login: {username} / {password}")   # debug line
            user = authenticate(request, username=username, password=password)
            print(f"Auth result: {user}")                      # debug line
            if user is not None:
                login(request, user)
                return redirect('dashboard')
            else:
                error = 'Invalid username or password!'
        else:
            print(f"❌ Login form errors: {form.errors}")      # debug line
    else:
        form = LoginForm()
    return render(request, 'modelform/login.html', {'form': form, 'error': error})

# ── Logout ─────────────────────────────────────────────────
def logout_view(request):
    logout(request)
    return redirect('login')

# ── Dashboard ──────────────────────────────────────────────
@login_required(login_url='login')
def dashboard_view(request):
    return render(request, 'modelform/dashboard.html')