from django.shortcuts import render
def home(request):
    return render(request,'home.html')
def doctors(request):
    listof_doctors=[
        'ridha',
        'raniya',
        'rayan'
    ]
    return render(request,'doctors.html',{'doctors':listof_doctors})
def patients(request):
    listof_patients=[
        'shamila',
        'saidalavi'
    ]
    return render(request,'patients.html',{'patients':listof_patients})