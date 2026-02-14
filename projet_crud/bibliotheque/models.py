from django.db import models

class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=100)   # nom saisi directement
    isbn = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.titre} ({self.auteur})"
from django.db import models
from django.utils import timezone
from .models import Livre

class Emprunt(models.Model):
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE)
    emprunteur = models.CharField(max_length=100)  # nom de la personne
    date_emprunt = models.DateField(default=timezone.now)
    date_retour = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.livre.titre} emprunté par {self.emprunteur}"
