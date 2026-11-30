from django.urls import path

from . import views

app_name = 'mini'

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('connexion/', views.Connexion.as_view(), name='login'),
    path('deconnexion/', views.Deconnexion.as_view(), name='logout'),
    path('espace/', views.tableau_de_bord, name='dashboard'),
]
