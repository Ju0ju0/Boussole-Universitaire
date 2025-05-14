from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'BU/index.html')

def Admin(request):
    return render(request, 'BU/Admin.html')

