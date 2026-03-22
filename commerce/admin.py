from django.contrib import admin
from .models import Produit, Panier, Commande, Client, LigneCommande
from django.contrib.auth.models import User

# 🔥 on enlève TOUS les @admin.register

class ProduitAdmin(admin.ModelAdmin):
    list_display = ("nom", "prix", "stock")
    search_fields = ("nom",)
    list_filter = ("prix",)

class PanierAdmin(admin.ModelAdmin):
    list_display = ("produit", "quantite", "total")

class ClientAdmin(admin.ModelAdmin):
    list_display = ("nom", "adresse", "date_inscription")
    search_fields = ("nom",)

from django.contrib import admin
from .models import Commande

class CommandeAdmin(admin.ModelAdmin):
    list_display = ('id', 'client', 'total', 'statut', 'date')
    list_filter = ('statut', 'date')

admin.site.register(Commande, CommandeAdmin)


class LigneCommandeAdmin(admin.ModelAdmin):
    list_display = ('commande', 'produit', 'quantite', 'prix_total')

    def prix_total(self, obj):
        return obj.produit.prix * obj.quantite

    prix_total.short_description = "Total"


models_admin = [
    (Produit, admin.ModelAdmin),
    (Panier, admin.ModelAdmin),
    (Commande, CommandeAdmin),
    (Client, admin.ModelAdmin),
    (LigneCommande, LigneCommandeAdmin),
]

for model, admin_class in models_admin:
    try:
        admin.site.register(model, admin_class)
    except admin.sites.AlreadyRegistered:
        pass