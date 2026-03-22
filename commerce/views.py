 
from django.shortcuts import redirect, render, get_object_or_404 
from .models import Produit, Panier
from .cart import Panier
from .models import Produit, Commande
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Produit, Commande, Client
from .forms import ProduitForm
from django.contrib.auth import login, authenticate, logout
from .forms import SignupForm
from .models import Produit, LigneCommande, Paiement

@login_required
def liste_produits(request):
    produits = Produit.objects.all() 
    return render(request, 'liste_produits.html', {'produits': produits}) 


def detail_produit(request, produit_id):
    produit = get_object_or_404(Produit, id=produit_id) 
    return render(request, 'detail_produit.html', {'produit': produit}) 

def supprimer_panier(request, produit_id):
    ligne = LigneCommande.objects.get(produit_id=produit_id)
    ligne.delete()
    return redirect('panier') 
 
def panier(request):
    lignes = LigneCommande.objects.all()
    return render(request, "panier.html", {"lignes": lignes})

def paiement(request):
    return render(request, 'paiement.html')


def choisir_paiement(request): 
    return render(request, 'paiement.html')

def paiement_orange(request):
    return render(request, 'paiement_orange.html')

def paiement_airtel(request):
    return render(request, 'paiement_airtel.html')

def paiement_mpesa(request):
    return render(request, 'paiement_mpesa.html')

from .models import Commande, Client, LigneCommande

def passer_commande(request):
    panier = request.session.get("panier", [])

    if not panier:
        return redirect('voir_panier')

    # récupérer le client lié au user connecté
    client = Client.objects.get(user=request.user)

    # créer la commande
    commande = Commande.objects.create(
        client=client,
        statut="en_attente"
    )

    # ajouter les produits
    for item in panier:
        LigneCommande.objects.create(
            commande=commande,
            produit_id=item["id"],
            quantite=item["quantite"]
        )

    # vider le panier
    request.session["panier"] = []

    return redirect('confirmation_commande')

def suivre_commande(request, commande_id):
    commande = get_object_or_404(Commande, id=commande_id)
    return render(request, "suivre_commande.html", {"commande": commande})


def ajouter_panier(request, produit_id):
    produit = get_object_or_404(Produit, id=produit_id)

    panier = request.session.get('panier', [])

    trouve = False

    for item in panier:
        if item.get('id') == produit.id:  # 🔥 FIX ICI
            item['quantite'] += 1
            trouve = True
            break

    if not trouve:
        panier.append({
            'id': produit.id,
            'nom': produit.nom,
            'prix': float(produit.prix),
            'quantite': 1,
        })

    request.session['panier'] = panier
    request.session.modified = True

    return redirect('voir_panier')

def supprimer_panier(request, produit_id):
    panier = request.session.get("panier", [])
    panier = [item for item in panier if item["produit_id"] != produit_id]
    request.session["panier"] = panier
    return redirect("voir_panier")

from django.shortcuts import render

def voir_panier(request):
    panier = request.session.get("panier", [])
    total = sum(item["prix"] * item["quantite"] for item in panier)

    return render(request, "panier.html", {
        "panier": panier,
        "total": total
    })

from .models import Produit, Commande, Client

def dashboard_admin(request):
    produits_count = Produit.objects.count()
    clients_count = Client.objects.count()

    # Commandes en attente
    commandes_encours = Commande.objects.filter(statut="en_attente").count()

    # Paiements en attente
    paiements_en_attente_count = Paiement.objects.filter(statut="en_attente").count()

    # Revenus (corrigé aussi 👇 attention au statut)
    revenus_totaux = sum(
        c.total() for c in Commande.objects.filter(statut="livrée")
    )

    return render(request, "dashboard_admin.html", {
        "produits_count": produits_count,
        "clients_count": clients_count,
        "commandes_encours": commandes_encours,
        "paiements_en_attente_count": paiements_en_attente_count,
        "total_revenus": revenus_totaux
    })

def commandes_admin(request):
    commandes = Commande.objects.filter(statut="en_attente")
    return render(request, "commandes.html", {"commandes": commandes})




from .models import Client

def admin_clients(request):
    clients = Client.objects.all()
    return render(request, "admin_clients.html", {"clients": clients})

from .models import Commande

def admin_paiements(request):
    # On ne montre que les paiements en attente
    paiements = Paiement.objects.filter(statut="en_attente")
    return render(request, "admin_paiements.html", {"paiements": paiements})

def ajouter_produit(request):
    form = ProduitForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        form.save()
        return redirect('liste_produits')

    return render(request, "ajouter_produit.html", {"form": form})

def modifier_produit(request, id):
    produit = get_object_or_404(Produit, id=id)
    form = ProduitForm(request.POST or None, request.FILES or None, instance=produit)

    if form.is_valid():
        form.save()
        return redirect('liste_produits')

    return render(request, "modifier_produit.html", {"form": form})

def supprimer_produit(request, id):
    produit = get_object_or_404(Produit, id=id)

    if request.method == "POST":
        produit.delete()
        return redirect('liste_produits')

    return render(request, "supprimer_produit.html", {"produit": produit})

from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import render, redirect

from .models import Client

def signup(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]
        password1 = request.POST["password1"]
        password2 = request.POST["password2"]

        if password1 != password2:
            messages.error(request, "Les mots de passe ne correspondent pas")
            return redirect("signup")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Nom déjà utilisé")
            return redirect("signup")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        # 🔥 ICI LA MAGIE
        Client.objects.create(user=user)
        print("CLIENT CRÉÉ")

        return redirect("login")

    return render(request, "client_signup.html")


from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:

            # 🔥 BLOQUER ADMIN ICI
            if user.is_staff:
                return redirect('/admin/')  # admin va vers Django admin

            login(request, user)
            return redirect('produit_client')  # client seulement

    return render(request, "client_login.html")


from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    logout(request)
    return redirect('login')

def produit_client(request):
    produits = Produit.objects.all()
    return render(request, "produit_client.html", {"produits": produits})


from django.shortcuts import redirect

from django.shortcuts import get_object_or_404, redirect
from .models import Commande

def valider_commande(request, commande_id):
    commande = get_object_or_404(Commande, id=commande_id)
    commande.statut = "Livrée"   # ou "Expédiée" selon ton workflow
    commande.save()
    return redirect("commandes")  # redirige vers la liste des commandes admin

from django.shortcuts import get_object_or_404, redirect
from .models import Commande

def refuser_commande(request, commande_id):
    commande = get_object_or_404(Commande, id=commande_id)
    commande.statut = "Refusée"   # ajoute ce statut dans ton modèle si nécessaire
    commande.save()
    return redirect("commandes")  # redirige vers la liste des commandes admin

def confirmation_commande(request):
    return render(request, "confirmation_commande.html")


def valider_commande(request, commande_id):
    commande = Commande.objects.get(id=commande_id)
    commande.statut = "validée"
    commande.save()
    return redirect("commandes")  # redirige vers la liste des commandes

def annuler_commande(request, commande_id):
    commande = Commande.objects.get(id=commande_id)
    commande.statut = "annulée"
    commande.save()
    return redirect("commandes")

from django.core.mail import send_mail
from django.shortcuts import redirect, get_object_or_404

def valider_commande(request, commande_id):
    commande = get_object_or_404(Commande, id=commande_id)
    commande.statut = "validée"
    commande.save()

    # Envoi d’email au client
    send_mail(
        subject="Mise à jour de votre commande",
        message=f"Votre commande #{commande.id} a été {commande.statut}.",
        from_email="noreply@tonsite.com",
        recipient_list=[commande.client.email],
    )

    return redirect("commandes")  # redirige vers la liste des commandes


def annuler_commande(request, commande_id):
    commande = get_object_or_404(Commande, id=commande_id)
    commande.statut = "annulée"
    commande.save()

    send_mail(
        subject="Mise à jour de votre commande",
        message=f"Votre commande #{commande.id} a été {commande.statut}.",
        from_email="noreply@tonsite.com",
        recipient_list=[commande.client.email],
    )

    return redirect("commandes")

def creer_paiement(commande, statut="en_attente"):
    return Paiement.objects.create(
        commande=commande,
        client=commande.client,
        montant=commande.total(),
        statut=statut
    )

def valider_paiement(request, paiement_id):
    paiement = get_object_or_404(Paiement, id=paiement_id)
    paiement.statut = "validée"
    paiement.save()
    paiement.commande.statut = "payée"
    paiement.commande.save()
    return redirect("admin_paiements")

def refuser_paiement(request, paiement_id):
    paiement = get_object_or_404(Paiement, id=paiement_id)
    paiement.statut = "refusée"
    paiement.save()
    return redirect("admin_paiements")


from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def mes_commandes(request):
    commandes = Commande.objects.filter(client=request.user.client)
    return render(request, "mes_commandes.html", {"commandes": commandes})

@login_required
def mes_paiements(request):
    paiements = Paiement.objects.filter(client=request.user.client)
    return render(request, "mes_paiements.html", {"paiements": paiements})


from django.shortcuts import get_object_or_404, redirect, render

def payer_commande(request, commande_id):
    commande = get_object_or_404(Commande, id=commande_id)

    # Ici tu peux soit rediriger vers Stripe/PayPal,
    # soit créer un objet Paiement lié à la commande
    paiement = Paiement.objects.create(
        commande=commande,
        client=commande.client,
        montant=commande.total(),
        statut="en_attente"
    )

    return render(request, "payer_commande.html", {"commande": commande, "paiement": paiement})

def base_client(request):
    return render(request, "base_client.html")

def base_admin(request):
    return render(request, "base_admin.html")