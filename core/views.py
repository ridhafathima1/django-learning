from django.shortcuts import render,redirect,get_object_or_404
from .models import Patient,Doctor
from .forms import Patientform
def register_patient(request):
    if request.method=='POST':
        form=Patientform(request.Post)
        if form.is_valid():
            form.save
            return redirect('home')
    else:
        form=Patientform()
    return render(request,'register_patient.html',{'form':form})
def doctor(request):
    doctor=Doctor.objects.all()
    return render(request,'doctors.html',{'doctor':doctor})
def doctor_patient(request,id):
    doctor=get_object_or_404(Doctor,id=id)
    patients=doctor.patients.all()
    return render(request,'patients.html',{'doctor':doctor, ''
    'patients':patients})
