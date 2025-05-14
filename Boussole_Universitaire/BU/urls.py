# BU/urls.py
from django.urls import path
from .views import index, Admin

urlpatterns = [
    path('', index, name='index'),  # Route pour la page d'accueil
    path('Admin/', Admin, name='Admin'),
]