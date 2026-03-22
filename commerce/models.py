from django.contrib import admin
from django.db import models
from django.contrib.auth.models import User
from django.db import models

class Produit(models.Model):
    nom = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    image = models.ImageField(upload_to='produits/', blank=True, null=True)

    def __str__(self):
        return self.nom

class Commande(models.Model):
    STATUT_CHOICES = [
        ("EN_ATTENTE", "En attente"),
        ("VALIDEE", "Validée"),
        ("PAYEE", "Payée"),
        ("LIVREE", "Livrée"),
        ("REFUSEE", "Refusée"),
    ]

    client = models.ForeignKey('Client', on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="EN_ATTENTE")

    def total(self):
        return sum(
            ligne.quantite * ligne.produit.prix
            for ligne in self.lignecommande_set.all()
        )
class LigneCommande(models.Model):
    commande = models.ForeignKey("Commande", on_delete=models.CASCADE)
    produit = models.ForeignKey("Produit", on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField()


    @property
    def prix_total(self):
        return self.produit.prix * self.quantite

    def __str__(self):
        return f"{self.produit.nom} x {self.quantite}"


class Panier(models.Model):
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField(default=1)

    def total(self):
        return self.produit.prix * self.quantite

    def __str__(self):
        return f"{self.quantite} x {self.produit.nom}"

from django.db import models
from django.contrib.auth.models import User

class Client(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    telephone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.user.username

    @property
    def email(self):
        # ✅ On expose l'email de l'utilisateur lié
        return self.user.email
    

from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User

@receiver(post_save, sender=User)
def create_client(sender, instance, created, **kwargs):
    if created:
        Client.objects.create(user=instance)


from django.db import models

class Paiement(models.Model):
    commande = models.ForeignKey("Commande", on_delete=models.CASCADE, related_name="paiements")
    client = models.ForeignKey("Client", on_delete=models.CASCADE)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    statut = models.CharField(
        max_length=20,
        choices=[
            ("en_attente", "En attente"),
            ("validée", "Validée"),
            ("refusée", "Refusée"),
            ("livrée", "Livrée"),
        ],
        default="en_attente"
    )
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Paiement {self.id} - {self.client}"