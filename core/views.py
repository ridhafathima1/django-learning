from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,logout,login
def home(request):
    return render(request,'home.html')
def register(request):
    if request.method=='POST':
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirmpassword=request.POST.get('confirmpassword')
        if password==confirmpassword:
            User.objects.create_user(
                username=username,
                password=password,
                email=email,
                confirmpassword=confirmpassword
            )
        return redirect('login')
    return render(request,'register.html')
def user_login(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(
            request,username=username,
            password=password
        )
        if user is not None:
            login(request,user)
            request.session['username']=username
            return redirect('dashbord')
    return render(request,'login.html')
@login_required
def dashboard(request):
    username=request.session.get('username')
    return render(request,dashboard.html,{'username':username})
def user_logout(request):
    logout(request)
    request.session.flush()
    return redirect('home')

