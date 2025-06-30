from import_export import resources
from .models import Universite

class UniversiteResource(resources.ModelResource):
    class Meta:
        model = Universite
        fields = ('id_universite', 'ecole', 'domaine', 'etablissement', 'grade', 'mention', 'specialite', 'matieres')