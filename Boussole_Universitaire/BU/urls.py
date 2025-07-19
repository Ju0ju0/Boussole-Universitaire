# BU/urls.py
from django.urls import path
from .views import index, Admin, Inscription, Connexion, Universites, contact, Services, base_admin, liste_universites, import_universite, temoignages, modifier_universite, supprimer_universite,ajouter_universite

urlpatterns = [
    path('', index, name='index'),  # Route pour la page d'accueil
    path('Admin/', Admin, name='Admin'),
    path('Admin/Inscription.html/', Inscription, name='Inscription'),  # Inscription
    path('Admin/Connexion.html/', Connexion, name='Connexion'),  # Route pour la page de connexion
    path('Universites/', Universites, name='Universites'),  # Page Universites
    path('contact.html/', contact, name='contact'),  # Page Contact
    path('Services/', Services, name='Services'),  # Page Services
    path('Admin/base_admin.html/', base_admin, name='base_admin'),
    path('universites/', liste_universites, name='liste_universites'),
    path('admin/universite/import/', import_universite, name='import_universite'),
    path('import_universites/', import_universite, name='import_universites'),
    path('temoignages/', temoignages, name='temoignages'),
    path('universite/modifier/<int:id_universite>/', modifier_universite, name='modifier_universite'),
    path('universite/supprimer/<int:id_universite>/', supprimer_universite, name='supprimer_universite'),
    path('universite/ajouter/', ajouter_universite, name='ajouter_universite'),
]