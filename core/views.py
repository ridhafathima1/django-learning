from django.shortcuts import render
from .models import Doctor
def home(request):
    return render(request,'home.html')
def doctor(request):
    doctors=Doctor.objects.all()
    return render(request,'doctor.html',{'doctors':doctors})
