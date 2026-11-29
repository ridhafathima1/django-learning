

from django.shortcuts import render
def home(request):
    ridha=['r','i','d']
    return render(request,'home.html',{'ridha':ridha})