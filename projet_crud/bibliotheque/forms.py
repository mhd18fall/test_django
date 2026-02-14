from django import forms
from .models import Livre, Emprunt

class LivreForm(forms.ModelForm):
    class Meta:
        model = Livre
        fields = ['titre', 'auteur', 'isbn']

class EmpruntForm(forms.ModelForm):
    class Meta:
        model = Emprunt
        fields = ['livre', 'emprunteur', 'date_emprunt', 'date_retour']
        widgets = {
            'livre': forms.Select(attrs={'class': 'form-control'}),
            'emprunteur': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de l’emprunteur'}),
            'date_emprunt': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'date_retour': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
