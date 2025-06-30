from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from .forms import FormulaireInscription, FormulaireConnexion
from .models import Universite
from django.http import HttpResponse
from .admin import UniversiteResource 
from tablib import Dataset
from django.urls import reverse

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
    return render(request, 'BU/Admin/Inscription.html', {'form': form})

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
    return render(request, 'BU/Admin/Connexion.html', {'form': form})

def Universites(request):
    return render(request, 'BU/Universites.html')

def contact(request):
    return render(request, 'BU/contact.html')

def Services(request):
    return render(request, 'BU/services.html')

def base_admin(request):
    return render(request, 'BU/base_admin.html')

def liste_universites(request):
    universites = Universite.objects.all()  # Récupérer toutes les universités
    return render(request, 'BU/Admin/liste_universites.html', {'universites': universites})

def import_universite(request):
    message = ""
    errors = None
    if request.method == 'POST':
        file = request.FILES['file']
        resource = UniversiteResource()
        dataset = Dataset()
        dataset.load(file.read(), format='xlsx')

        result = resource.import_data(dataset, dry_run=True)
        if not result.has_errors():
            resource.import_data(dataset, dry_run=False)
            # Redirige vers la liste après succès
            return redirect('liste_universites')
        else:
            message = "Erreur lors de l'importation!"
            errors = result.row_errors()
    return render(request, 'BU/Admin/import_universite.html', {'message': message, 'errors': errors})