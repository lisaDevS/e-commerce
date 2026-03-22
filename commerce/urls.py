from django.urls import path 
from . import views 
from .views import commandes_admin, admin_clients, admin_paiements
from django.contrib.admin.views.decorators import staff_member_required
from .views import dashboard_admin, commandes_admin, liste_produits, ajouter_produit, produit_client
from .views import modifier_produit, supprimer_produit, supprimer_panier,confirmation_commande
from django.urls import path
from .views import signup, login_view, logout_view


urlpatterns = [ 
    path( '', views.liste_produits, name='liste_produits'), 
    path('produit/<int:produit_id>/', views.detail_produit, name='detail_produit'),
    path('produit/<int:produit_id>/', views.detail_produit, name='detail_produit'), 
    path('panier/supprimer/<int:produit_id>/', supprimer_panier, name='supprimer_panier'),
    path('paiement/choisir/', views.choisir_paiement, name='paiement'), 
    path('paiement/', views.paiement, name='paiement'),  # Stripe 
    path('paiement/orange/', views.paiement_orange, name='paiement_orange'), 
    path('paiement/airtel/', views.paiement_airtel, name='paiement_airtel'), 
    path('paiement/mpesa/', views.paiement_mpesa, name='paiement_mpesa'),


    path('', views.liste_produits, name='liste_produits'),
    path('produit/<int:produit_id>/', views.detail_produit, name='detail_produit'),
    path('panier/', views.voir_panier, name='voir_panier'),
    path('commande/', views.passer_commande, name='passer_commande'),
    path('commande/<int:commande_id>/', views.suivre_commande, name='suivre_commande'),


    path('panier/', views.voir_panier, name='voir_panier'),
    path('panier/ajouter/<int:produit_id>/', views.ajouter_panier, name='ajouter_panier'),
    path('panier/supprimer/<int:produit_id>/', views.supprimer_panier, name='supprimer_panier'),


    path('dashboard_admin/', staff_member_required(dashboard_admin), name='dashboard_admin'),
    path('liste-produits/', staff_member_required(liste_produits), name='liste_produits'),
    path('commandes/', (commandes_admin), name='commandes'),

    path('admin-clients/', admin_clients, name='admin_clients'),

    path('admin-paiements/', admin_paiements, name='admin_paiements'),

    path('ajouter_produit/', ajouter_produit, name='ajouter_produit'),

    path('modifier_produit/<int:id>/', modifier_produit, name='modifier_produit'),

    path('supprimer_produit/<int:id>/', supprimer_produit, name='supprimer_produit'),

    path('signup/', signup, name='signup'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),

    path('produits/', produit_client, name='produit_client'),

    
    path('panier/', views.voir_panier, name='voir_panier'),
    path('panier/ajouter/<int:produit_id>/', views.ajouter_panier, name='ajouter_panier'),

    path('confirmation/', confirmation_commande, name='confirmation_commande'),

    path('commandes/valider/<int:commande_id>/', views.valider_commande, name='valider_commande'),

    path('commandes/refuser/<int:commande_id>/', views.refuser_commande, name='refuser_commande'),

    path("admin-paiements/", views.admin_paiements, name="admin_paiements"),
    path("admin-paiements/valider/<int:paiement_id>/", views.valider_paiement, name="valider_paiement"),
    path("admin-paiements/refuser/<int:paiement_id>/", views.refuser_paiement, name="refuser_paiement"),

    path("mes-commandes/", views.mes_commandes, name="mes_commandes"),
    path("mes-paiements/", views.mes_paiements, name="mes_paiements"),

    path("paiement/<int:commande_id>/", views.payer_commande, name="payer_commande"),

    path("client/", views.base_client, name="base_client"),

    path("admin/", views.base_admin, name="base_admin"),


    
     
] 