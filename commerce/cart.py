from decimal import Decimal 
from django.conf import settings 
from .models import Produit 
 
class Panier: 
    def __init__(self, request): 
        self.session = request.session 
        panier = self.session.get(settings.CART_SESSION_ID) 
        if not panier: 
            panier = self.session[settings.CART_SESSION_ID] = {} 
        self.panier = panier 
 
    def ajouter(self, produit, quantite=1): 
        produit_id = str(produit.id) 
        if produit_id not in self.panier: 
            self.panier[produit_id] = {'quantite': 0, 'prix': str(produit.prix)} 
        self.panier[produit_id]['quantite'] += quantite 
        self.session.modified = True 
 
    def supprimer(self, produit): 
        produit_id = str(produit.id) 
        if produit_id in self.panier: 
            del self.panier[produit_id] 
            self.session.modified = True 
 
    def __iter__(self): 
        produit_ids = self.panier.keys() 
        produits = Produit.objects.filter(id__in=produit_ids) 
        for produit in produits: 
            panier_item = self.panier[str(produit.id)] 
            panier_item['produit'] = produit 
            panier_item['prix_total'] = Decimal(panier_item['prix']) * panier_item['quantite'] 
            yield panier_item 
 
    def total(self): 
        return sum(Decimal(item['prix']) * item['quantite'] for item in self.panier.values()) 
 
    def vider(self): 
        self.session[settings.CART_SESSION_ID] = {} 
        self.session.modified = True