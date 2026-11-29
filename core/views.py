from django.http import HttpResponse
def student(request,id):
    return HttpResponse(f"student id:{id}")