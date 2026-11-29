from django.shortcuts import render
def home(request):
    return render(request,'home.html')
def doctor(request):
    doctors=['ridha','raniya','rayan']
    return render(request,'doctor.html',{'doctors':doctors})
def patients(request):
    patients=['shamila','saidalavi']
    return render(request,'patient.html',{'patients':patients})
