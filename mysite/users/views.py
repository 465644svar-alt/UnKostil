from django.http import HttpResponse

def index(request):
    return HttpResponse("Users page for django test project")
