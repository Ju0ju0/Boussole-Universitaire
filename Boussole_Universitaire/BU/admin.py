from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import Universite

#         'NAME': 'boussole_universitaire',
#         'HOST': 'localhost',  # Adresse du serveur MySQL 
#         'PORT': '3306',  # Port par défaut de MySQL
#         'PASSWORD': 'Beki02',  # Mot de passe de l'utilisateur MySQL
class UniversiteResource(resources.ModelResource):
    class Meta:
        model = Universite
        fields = ('id', 'ecole', 'domaine', 'etablissement', 'grade', 'mention', 'specialite', 'matieres')

@admin.register(Universite)
class UniversiteAdmin(ImportExportModelAdmin):
    resource_class = UniversiteResource
    list_display = ('ecole', 'domaine', 'etablissement', 'grade', 'mention', 'specialite', 'matieres')
