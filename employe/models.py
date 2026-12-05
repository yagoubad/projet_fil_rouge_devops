from django.db import models
# DECLCLARATION DE LA CLASSE EMPLOYE POUR LA BASE DE DONNEES
class Employe(models.Model):
    nom = models.CharField(max_length=100)
    email = models.EmailField()
    poste = models.CharField(max_length=100)
    salaire = models.DecimalField(max_digits=10 , decimal_places=2)

    def __str__(self):
        return self.nom

