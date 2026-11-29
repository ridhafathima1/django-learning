

from django.shortcuts import render
def home(request):
    return render(request,'home.html',{'age':17})