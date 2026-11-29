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
def doctor(request):
    doctor=Doctor.objects.all()
    return render(request,'doctor.html',{'doctor':doctor})

    