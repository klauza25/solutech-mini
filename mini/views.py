"""Pages publiques et espace connecté du projet web minimal."""
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render
from django.urls import reverse_lazy


def accueil(request):
    """Page d'entrée, accessible sans compte."""
    return render(request, 'accueil.html')


@login_required
def tableau_de_bord(request):
    """Espace personnel : aucune donnée financière n'est calculée ici."""
    return render(request, 'tableau_de_bord.html')


class Connexion(LoginView):
    template_name = 'connexion.html'
    redirect_authenticated_user = True


class Deconnexion(LogoutView):
    next_page = reverse_lazy('mini:accueil')
