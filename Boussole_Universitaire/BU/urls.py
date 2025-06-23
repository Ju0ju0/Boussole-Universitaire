# BU/urls.py
from django.urls import path
from .views import index, Admin, Inscription, Connexion

urlpatterns = [
    path('', index, name='index'),  # Route pour la page d'accueil
    path('Admin/', Admin, name='Admin'),
    path('Admin/Pages/Inscription.html/', Inscription, name='Inscription'),  # Inscription
    path('Admin/Pages/Connexion.html/', Connexion, name='Connexion'),  # Route pour la page de connexion
]