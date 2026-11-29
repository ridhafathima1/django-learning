from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,logout,login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
def home(request):
    return render(request,'home.html')
def register(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        User.objects.create_user(
            username=username,
            password=password
        )
        return redirect('login')
    return render(request,'register.html')
