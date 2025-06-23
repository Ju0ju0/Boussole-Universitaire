from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class FormulaireInscription(UserCreationForm):
    email = forms.EmailField(required=True, label="Email")

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        labels = {
            'username': "Nom d'utilisateur",
            'email': "Adresse e-mail",
            'password1': "Mot de passe",
            'password2': "Confirmation du mot de passe",
        } 

class FormulaireConnexion(AuthenticationForm):
    class Meta:
        model = User
        fields = ['username', 'password']
        labels = {
            'username': "Nom d'utilisateur",
            'password': "Mot de passe",
        }