from django import forms
from .models import Produit
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CustomSignupForm(UserCreationForm):
    class Meta:
        models = User
        fields = ['username','password1','password2']
        labels = {
            'username': "Nom d'utilisateur",
            'password1' : 'Mot de passe',
            'password2' : 'Confirmer le mot de passe'
        }


class ProduitForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = ['nom', 'prix', 'stock', 'image']
 

class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']