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
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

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
    # Compatible avec tous les SGBD : on filtre les doublons côté Python
    seen = set()
    universites_uniques = []
    
    for u in Universite.objects.order_by('ecole'):
        if u.ecole not in seen:
            universites_uniques.append(u)
            seen.add(u.ecole)

    champs = ['id_universite', 'ecole', 'domaine', 'etablissement', 'grade', 'mention', 'specialite', 'matieres']
    universites_excel = []
    images = [
        'assets/img/team/UK.jpg',
        'assets/img/team/IPNET.jpg',
        'assets/img/team/IAI.jpg',
        'assets/img/team/IADSS.jpg'
        'assets/img/team/UL.jpg',
        'assets/img/team/ESGIS.jpg',
        'assets/img/team/esgis.jpg',
        'assets/img/team/FATAD.jpg',
        'assets/img/team/US.jpg',
        'assets/img/team/UL.jpg',
        'assets/img/team/UN.jpg',
        'assets/img/team/US.jpg',
        'assets/img/team/UL.jpg',
        'assets/img/team/UN.jpg',
        'assets/img/team/US.jpg',
        'assets/img/team/UL.jpg',
        'assets/img/team/UN.jpg',
    ]

    if request.method == 'POST' and request.FILES.get('excel_file'):
        excel_file = request.FILES['excel_file']
        try:
            df = pd.read_excel(excel_file)
            df.columns = [
                col.lower()
                .replace('é', 'e')
                .replace('è', 'e')
                .replace('ê', 'e')
                .replace('à', 'a')
                .replace('ç', 'c')
                .replace('ï', 'i')
                .replace('ô', 'o')
                .replace('û', 'u')
                .replace('â', 'a')
                .replace('î', 'i')
                .replace('ù', 'u')
                .replace('ë', 'e')
                .replace(' ', '')
                .replace('_', '')
                for col in df.columns
            ]
            df = df.replace({np.nan: ''})
            universites_excel = df.to_dict(orient='records')
        except Exception as e:
            # Gérer l'exception, log ou afficher un message d'erreur
            universites_excel = []

    return render(request, 'BU/Universites.html', {
        'universites': universites_uniques,
        'champs': champs,
        'universites_excel': universites_excel,
        'images': images  # Ajout des images au contexte
    })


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

def universite_domaines(request, id_universite):
    universite = Universite.objects.get(id_universite=id_universite)
    domaines = universite.domaine.split(',') if universite.domaine else []
    return render(request, 'BU/Utilisateur/universite_domaines.html', {
        'universite': universite,
        'domaines': domaines
    })

def universite_detail(request, id_universite):
    universite = Universite.objects.get(id_universite=id_universite)
    domaines = Universite.objects.filter(ecole=universite.ecole)
    domaines_list = []
    for d in domaines:
        domaines_list.append({
            'nom': d.domaine,
            'etablissement': d.etablissement,
            'grade': d.grade,
            'mention': d.mention,
            'specialite': d.specialite,
            'matieres': d.matieres,
        })
    universite.domaines_list = domaines_list
    return render(request, 'BU/Utilisateur/universite_detail.html', {'universite': universite})

def universite_domaine_info(request, id_universite, domaine_index):
    universite = Universite.objects.get(id_universite=id_universite)
    domaines = Universite.objects.filter(ecole=universite.ecole)
    domaines_list = []
    for d in domaines:
        domaines_list.append({
            'nom': d.domaine,
            'etablissement': d.etablissement,
            'grade': d.grade,
            'mention': d.mention,
            'specialite': d.specialite,
            'matieres': d.matieres,
        })
    try:
        domaine_info = domaines_list[domaine_index]
    except IndexError:
        domaine_info = None
    return render(request, 'BU/Utilisateur/domaine_info.html', {
        'universite': universite,
        'domaine': domaine_info
    })

def import_universite(request):
    if request.method == 'POST':
        # Ici tu traites le formulaire d'importation
        # ... ton code d'importation ...
        return redirect('Connexion')  # Redirige vers la page de connexion après import
    return render(request, 'BU/Utilisateur/import_universite.html')

def export_universite(request):
    # Exporter uniquement les domaines (pas toute l'université)
    if request.method == 'POST':
        domaines = Universite.objects.values(
            'domaine', 'etablissement', 'grade', 'mention', 'specialite', 'matieres'
        )
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="domaines.pdf"'
        p = canvas.Canvas(response, pagesize=letter)
        width, height = letter
        y = height - 50

        # Titre
        p.setFont("Helvetica-Bold", 14)
        p.drawString(50, y, "Tableau des domaines")
        y -= 30

        # En-têtes du tableau
        headers = ["Domaine", "Etablissement", "Grade", "Mention", "Spécialité", "Matières"]
        p.setFont("Helvetica-Bold", 10)
        x_list = [50, 150, 270, 340, 420, 520]
        for i, header in enumerate(headers):
            p.drawString(x_list[i], y, header)
        y -= 20
        p.setFont("Helvetica", 9)

        # Lignes du tableau
        for d in domaines:
            row = [
                d['domaine'],
                d['etablissement'],
                d['grade'],
                d['mention'],
                d['specialite'],
                d['matieres']
            ]
            for i, cell in enumerate(row):
                p.drawString(x_list[i], y, str(cell))
            y -= 18
            if y < 50:
                p.showPage()
                y = height - 50
                p.setFont("Helvetica-Bold", 10)
                for i, header in enumerate(headers):
                    p.drawString(x_list[i], y, header)
                y -= 20
                p.setFont("Helvetica", 9)
        p.save()
        return response
    return render(request, 'BU/Utilisateur/export_universite.html')

def import_domaines(request):
    message = ""
    errors = None
    domaines_excel = []
    if request.method == 'POST':
        excel_file = request.FILES.get('excel_file')
        if not excel_file:
            message = "Aucun fichier reçu."
        else:
            try:
                import pandas as pd
                import numpy as np
                df = pd.read_excel(excel_file)
                df = df.replace({np.nan: ''})
                domaines_excel = df.to_dict(orient='records')
                for row in domaines_excel:
                    Universite.objects.create(
                        domaine =row.get('domaine', ''),                       
                        etablissement=row.get('etablissement', ''),
                        grade=row.get('grade', ''),
                        mention=row.get('mention', ''),
                        specialite=row.get('specialite', ''),
                        matieres=row.get('matieres', '')
                    )
                message = "Importation des domaines réussie."
            except Exception as e:
                message = f"Erreur lors de l'import : {e}"
    return render(request, 'BU/Utilisateur/import_domaines.html', {
        'message': message,
        'errors': errors,
        'domaines_excel': domaines_excel
    })

def export_domaine(request, id_universite, domaine_index):
    universite = Universite.objects.get(id_universite=id_universite)
    domaines = Universite.objects.filter(ecole=universite.ecole)
    domaines_list = []
    for d in domaines:
        domaines_list.append({
            'domaine': d.domaine,
            'etablissement': d.etablissement,
            'grade': d.grade,
            'mention': d.mention,
            'specialite': d.specialite,
            'matieres': d.matieres,
        })
    try:
        domaine_info = domaines_list[domaine_index]
    except IndexError:
        domaine_info = None

    if request.method == 'POST' and domaine_info:
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfgen import canvas
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="domaine.pdf"'
        p = canvas.Canvas(response, pagesize=letter)
        width, height = letter
        y = height - 50

        p.setFont("Helvetica-Bold", 14)
        p.drawString(50, y, "Informations du domaine")
        y -= 30

        headers = ["Domaine", "Etablissement", "Grade", "Mention", "Spécialité", "Matières"]
        values = [
            domaine_info['domaine'],
            domaine_info['etablissement'],
            domaine_info['grade'],
            domaine_info['mention'],
            domaine_info['specialite'],
            domaine_info['matieres']
        ]
        p.setFont("Helvetica-Bold", 12)
        for i, header in enumerate(headers):
            p.drawString(50, y, f"{header} :")
            p.setFont("Helvetica", 12)
            p.drawString(180, y, str(values[i]))
            y -= 25
            p.setFont("Helvetica-Bold", 12)
        p.save()
        return response

    # Affiche un bouton d'export dans le template
    return render(request, 'BU/Utilisateur/export_domaine.html', {
        'universite': universite,
        'domaine': domaine_info
    })