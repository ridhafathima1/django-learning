from django.http import HttpResponse
def home(request,id):
    return HttpResponse(f"student id:{id}")