from django import forms
from .models import Livre, Emprunt, Author

class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['nom']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de l\'auteur'}),
        }

class LivreForm(forms.ModelForm):
    class Meta:
        model = Livre
        fields = ['titre', 'auteur', 'isbn']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre du livre'}),
            'auteur': forms.Select(attrs={'class': 'form-select'}),
            'isbn': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ISBN'}),
        }

class EmpruntForm(forms.ModelForm):
    class Meta:
        model = Emprunt
        fields = ['livre', 'dateEmprunt', 'dateRetour']
        widgets = {
            'livre': forms.Select(attrs={'class': 'form-select'}),
            'dateEmprunt': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'dateRetour': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
