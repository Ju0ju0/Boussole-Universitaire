from django.db import models

# Create your models here.
# models.py
class Localisation(models.Model):
    adresse = models.CharField(max_length=255)
    ville = models.CharField(max_length=100)
    def __str__(self):
        return f"{self.ville}, {self.adresse}"

class Universite(models.Model):
    id_universite = models.AutoField(primary_key=True)
    ecole = models.CharField(max_length=200, default='Inconnu')  # Ajoutez une valeur par défaut
    domaine = models.CharField(max_length=200, default='Inconnu')
    etablissement = models.CharField(max_length=200, default='Inconnu')
    grade = models.CharField(max_length=100, default='Inconnu')
    mention = models.CharField(max_length=100, blank=True, null=True)
    specialite = models.CharField(max_length=200, blank=True, null=True)
    matieres = models.TextField(blank=True, null=True)
    def __str__(self):  
        return self.ecole

class Bourse(models.Model):
    id_bourse = models.AutoField(primary_key=True)
    montant = models.FloatField()
    duree = models.IntegerField()
    etudiant = models.CharField(max_length=100)

    def __str__(self):
        return f"Bourse de {self.montant} pour {self.etudiant}"

class Partenaire(models.Model):
    id_partenaire = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=100)
    adresse = models.CharField(max_length=255)

    def __str__(self):
        return self.nom

class Filiere(models.Model):
    id_universite = models.ForeignKey(Universite, on_delete=models.CASCADE)
    nom = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.nom

class PersonneRecommande(models.Model):
    id_personne = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return f"{self.prenom} {self.nom}"

class Discussion(models.Model):
    id_discussion = models.AutoField(primary_key=True)
    titre = models.CharField(max_length=100)
    date_creation = models.DateField()

    def __str__(self):
        return self.titre

class Bachelier(models.Model):
    id_bachelier = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField()

    def __str__(self):
        return f"{self.prenom} {self.nom}"

class Comparaison(models.Model):
    id_comparaison = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

class Resultats(models.Model):
    rang = models.IntegerField()
    pourcentage = models.FloatField()

    def __str__(self):
        return f"Rang: {self.rang}, Pourcentage: {self.pourcentage}"

class Archives(models.Model):
    id_archive = models.AutoField(primary_key=True)
    nom_fichier = models.CharField(max_length=255)
    date_creation = models.DateField()

    def __str__(self):
        return self.nom_fichier

class Telechargement(models.Model):
    id_telechargement = models.AutoField(primary_key=True)
    nom_fichier = models.CharField(max_length=255)
    utilisateur = models.CharField(max_length=100)

    def __str__(self):
        return self.nom_fichier

class Recherche(models.Model):
    id_recherche = models.AutoField(primary_key=True)
    titre = models.CharField(max_length=100)
    date = models.DateField()
    contenu = models.TextField()

    def __str__(self):
        return self.titre

class Critere(models.Model):
    libelle = models.CharField(max_length=100)

    def __str__(self):
        return self.libelle

class Question(models.Model):
    id_question = models.AutoField(primary_key=True)
    contenu = models.TextField()
    date_poste = models.DateField()

    def __str__(self):
        return f"Question {self.id_question}"

class Reponse(models.Model):
    id_reponse = models.AutoField(primary_key=True)
    contenu = models.TextField()
    date_poste = models.DateField()

    def __str__(self):
        return f"Réponse {self.id_reponse}"