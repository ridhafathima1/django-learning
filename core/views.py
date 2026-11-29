from django.shortcuts import redirect,render
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
def home(request):
    return render(request,'home.html')
def register(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        email=request.POST.get('email')
        conformation_password=request.POST.get('conformation_password')
        if password==conformation_password:
            User.objects.create_user(
                username=username,
                password=password,
                email=email
            )
        return redirect('login')
    return render(request,'register.html')
def user_login(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(
            request,
            username=username,
            password=password
        )
        if user is not None:
            login(request,user)
            request.session['username']=username
            return redirect('dashboard')
    return render(request,'login.html')
@login_required
def dashboard(request):
    username=request.session.get('username')
    return render(request,'dashboard.html',{'username':username})
def user_logout(request):
    logout(request)
    request.session.flush()
    return redirect('home')

