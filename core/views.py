from django.shortcuts import redirect,render,get_object_or_404
from .models import Doctor,Patient
from .forms import Patientform
def register_patient(request):
    if request.method=="POST":
        form=Patientform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=Patientform()
def doctors(request):
    doctor=Doctor.objects.all()
    return render(request,'doctor.html',{'doctor':doctor})
def doctor_patient(request,id):
    doctor=get_object_or_404(Doctor,id=id)
    patients=doctor.patients.all()
    return render(request,'patient.html',{'doctor':doctor,'patients':patients})
