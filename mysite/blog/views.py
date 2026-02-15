from django.http import HttpResponse

def index(request):
    return HttpResponse("Blog page for test app Django")
