# BU/urls.py
from django.urls import path
from .views import index, Admin, Inscription, Connexion, Universites, contact, Services

urlpatterns = [
    path('', index, name='index'),  # Route pour la page d'accueil
    path('Admin/', Admin, name='Admin'),
    path('Admin/Pages/Inscription.html/', Inscription, name='Inscription'),  # Inscription
    path('Admin/Pages/Connexion.html/', Connexion, name='Connexion'),  # Route pour la page de connexion
    path('About/', Universites, name='Universites'),  # Page About
    path('contact.html/', contact, name='contact'),  # Page Contact
    path('Services/', Services, name='Services'),  # Page Services
]