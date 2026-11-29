class Mymiddleware:
    def __init__(self,response):
        self.response=response
    def __call__(self,request):
        print("requestedpath",request.path)
        response=self.response(request)
        return response  