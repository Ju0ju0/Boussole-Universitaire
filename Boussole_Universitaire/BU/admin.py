from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import Universite

class UniversiteResource(resources.ModelResource):
    class Meta:
        model = Universite
        fields = ('id_universite', 'ecole', 'domaine', 'etablissement', 'grade', 'mention', 'specialite', 'matieres')

@admin.register(Universite)
class UniversiteAdmin(ImportExportModelAdmin):  # Utilisez ImportExportModelAdmin si vous voulez l'import/export
    resource_class = UniversiteResource
    list_display = ('id_universite', 'ecole', 'domaine', 'etablissement', 'grade', 'mention', 'specialite')