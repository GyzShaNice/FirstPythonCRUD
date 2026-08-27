from django.db import models

# Create your models here.
class Employe(models.Model):
    nom = models.CharField(max_length=100,blank=True)
    prenom = models.CharField(max_length=100,blank=True)
    email= models.EmailField(unique=True,blank=True)
    telephone = models.CharField(max_length=100,blank=True)
    poste = models.CharField(max_length=50,blank=True)
    date_embauche = models.DateField(null=True)


def __str__(self):
    return self.nom