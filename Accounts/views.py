from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm,UserCreationForm
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required
# Create your views here.
def register_view(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and  form.is_valid():
        form.save()
        
        return redirect("login")
    
    return render(request , 'public/register.html',{"form":form})

def login_view(request):
    form = AuthenticationForm(request, data=request.POST or None)

    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        messages.success(request, 'Welcome! You are logged in successfully.')
        
        if user.profile.role == "customer":
            return redirect("customer_dashboard")
        elif user.profile.role == "agent":
            return redirect("agent_dashboard")
        elif user.profile.role == "admin":
            return redirect("admin_dashboard")

    return render(request, 'public/login.html', {"form": form})



@login_required
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, "Logged out successfully")
        return redirect("login")
    return render(request)
