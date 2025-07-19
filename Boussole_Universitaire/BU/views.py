from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from .forms import FormulaireInscription, FormulaireConnexion
from .models import Universite
from django.http import HttpResponse
from .admin import UniversiteResource 
from tablib import Dataset
from django.urls import reverse
import pandas as pd
import numpy as np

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
    universites = Universite.objects.all()
    champs = ['id_universite', 'ecole', 'domaine', 'etablissement', 'grade', 'mention', 'specialite', 'matieres']
    universites_excel = []
    if request.method == 'POST' and request.FILES.get('excel_file'):
        excel_file = request.FILES['excel_file']
        try:
            df = pd.read_excel(excel_file)
            df.columns = [col.lower().replace('é', 'e').replace('è', 'e').replace('ê', 'e').replace('à', 'a').replace('ç', 'c').replace('ï', 'i').replace('ô', 'o').replace('û', 'u').replace('â', 'a').replace('î', 'i').replace('ù', 'u').replace('ë', 'e').replace(' ', '').replace('_', '') for col in df.columns]
            df = df.replace({np.nan: ''})
            universites_excel = df.to_dict(orient='records')
        except Exception as e:
            universites_excel = []
    return render(request, 'BU/Universites.html', {'universites': universites, 'champs': champs, 'universites_excel': universites_excel})

def contact(request):
    message_envoye = False
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        # Ici tu peux traiter le message (envoi email, sauvegarde, etc.)
        message_envoye = True
    return render(request, 'BU/contact.html', {'message_envoye': message_envoye})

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
    champs = ['id_universite', 'ecole', 'domaine', 'etablissement', 'grade', 'mention', 'specialite', 'matieres']
    universites_excel = []
    if request.method == 'POST':
        excel_file = request.FILES.get('excel_file')
        if not excel_file:
            message = "Aucun fichier reçu."
        else:
            try:
                df = pd.read_excel(excel_file)
                df.columns = [col.lower().replace('é', 'e').replace('è', 'e').replace('ê', 'e').replace('à', 'a').replace('ç', 'c').replace('ï', 'i').replace('ô', 'o').replace('û', 'u').replace('â', 'a').replace('î', 'i').replace('ù', 'u').replace('ë', 'e').replace(' ', '').replace('_', '') for col in df.columns]
                df = df.replace({np.nan: ''})
                universites_excel = df.to_dict(orient='records')
                for _, row in df.iterrows():
                    Universite.objects.create(
                        ecole=row.get('ecole', ''),
                        domaine=row.get('domaine', ''),
                        etablissement=row.get('etablissement', ''),
                        grade=row.get('grade', ''),
                        mention=row.get('mention', ''),
                        specialite=row.get('specialite', ''),
                        matieres=row.get('matieres', '')
                    )
                message = "Importation réussie. Voici les universités importées :"
            except Exception as e:
                message = f"Erreur lors de l'import : {e}"
    # Ne pas récupérer la liste des universités ici
    return render(request, 'BU/Admin/import_universite.html', {
        'message': message,
        'errors': errors,
        'champs': champs,
        'universites_excel': universites_excel
    })

def temoignages(request):
    return render(request, 'BU/temoignages.html')

def modifier_universite(request, id_universite):
    universite = Universite.objects.get(id_universite=id_universite)
    if request.method == 'POST':
        universite.ecole = request.POST.get('ecole', universite.ecole)
        universite.domaine = request.POST.get('domaine', universite.domaine)
        universite.etablissement = request.POST.get('etablissement', universite.etablissement)
        universite.grade = request.POST.get('grade', universite.grade)
        universite.mention = request.POST.get('mention', universite.mention)
        universite.specialite = request.POST.get('specialite', universite.specialite)
        universite.matieres = request.POST.get('matieres', universite.matieres)
        universite.save()
        return redirect('liste_universites')
    return render(request, 'BU/Admin/modifier_universite.html', {'universite': universite})

def supprimer_universite(request, id_universite):
    universite = Universite.objects.get(id_universite=id_universite)
    if request.method == 'POST':
        universite.delete()
        return redirect('liste_universites')
    return render(request, 'BU/Admin/supprimer_universite.html', {'universite': universite})

def ajouter_universite(request):
    if request.method == 'POST':
        ecole = request.POST.get('ecole')
        domaine = request.POST.get('domaine')
        etablissement = request.POST.get('etablissement')
        grade = request.POST.get('grade')
        mention = request.POST.get('mention')
        specialite = request.POST.get('specialite')
        matieres = request.POST.get('matieres')
        Universite.objects.create(
            ecole=ecole,
            domaine=domaine,
            etablissement=etablissement,
            grade=grade,
            mention=mention,
            specialite=specialite,
            matieres=matieres
        )
        return redirect('liste_universites')
    return render(request, 'BU/Admin/ajouter_universite.html')