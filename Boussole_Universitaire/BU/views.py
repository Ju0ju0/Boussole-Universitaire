from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from .forms import FormulaireInscription, FormulaireConnexion

# Create your views here.
def index(request):
    return render(request, 'BU/index.html')

def Admin(request):
    return render(request, 'BU/Admin.html')



def Inscription(request):
    if request.method == 'POST':
        form = FormulaireInscription(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('Admin')
    else:
        form = FormulaireInscription()
    return render(request, 'BU/Pages/Inscription.html', {'form': form})

def Connexion(request):
    if request.method == 'POST':
        form = FormulaireConnexion(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('Admin')
    else:
        form = FormulaireConnexion()
    return render(request, 'BU/Pages/Connexion.html', {'form': form})

def Universites(request):
    return render(request, 'BU/Universites.html')

def contact(request):
    return render(request, 'BU/contact.html')

def Services(request):
    return render(request, 'BU/services.html')