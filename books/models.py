from django.db import models

class Author(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='livres')
    isbn = models.CharField(max_length=13, unique=True)

    def __str__(self):
        return self.titre

class Emprunt(models.Model):
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE, related_name='emprunts')
    dateEmprunt = models.DateField()
    dateRetour = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Emprunt de {self.livre.titre} le {self.dateEmprunt}"
