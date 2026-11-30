"""Tests du socle web minimal, exécutés sur la base de test Django."""
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

Utilisateur = get_user_model()


class SiteWebMiniTest(TestCase):
    def test_l_accueil_est_public(self):
        reponse = self.client.get(reverse('mini:accueil'))

        self.assertEqual(reponse.status_code, 200)
        self.assertContains(reponse, 'Solutech Mini')
        self.assertContains(reponse, 'Se connecter')

    def test_lespace_est_reserve_aux_comptes_connectes(self):
        reponse = self.client.get(reverse('mini:dashboard'))

        self.assertEqual(reponse.status_code, 302)
        self.assertIn(reverse('mini:login'), reponse.url)

    def test_connexion_ouvre_lespace(self):
        Utilisateur.objects.create_user(
            username='eleve-mini', password='MotDePasseFort123!'
        )

        reponse = self.client.post(
            reverse('mini:login'),
            {'username': 'eleve-mini', 'password': 'MotDePasseFort123!'},
            follow=True,
        )

        self.assertEqual(reponse.status_code, 200)
        self.assertContains(reponse, 'Bienvenue')
        self.assertContains(reponse, 'eleve-mini')

    def test_deconnexion_revient_a_laccueil(self):
        Utilisateur.objects.create_user(
            username='eleve-mini', password='MotDePasseFort123!'
        )
        self.client.login(username='eleve-mini', password='MotDePasseFort123!')

        reponse = self.client.post(reverse('mini:logout'), follow=True)

        self.assertContains(reponse, 'Se connecter')
        self.assertEqual(reponse.context['user'].is_authenticated, False)

    def test_lien_admin_django_uniquement_pour_le_superutilisateur(self):
        utilisateur = Utilisateur.objects.create_user(
            username='simple-mini', password='MotDePasseFort123!'
        )
        self.client.force_login(utilisateur)
        reponse = self.client.get(reverse('mini:dashboard'))
        self.assertNotContains(reponse, reverse('admin:index'))

        superutilisateur = Utilisateur.objects.create_superuser(
            username='admin-mini', password='MotDePasseFort123!'
        )
        self.client.force_login(superutilisateur)
        reponse = self.client.get(reverse('mini:dashboard'))
        self.assertContains(reponse, reverse('admin:index'))

    def test_l_admin_django_repond_pour_le_superutilisateur(self):
        superutilisateur = Utilisateur.objects.create_superuser(
            username='admin-mini', password='MotDePasseFort123!'
        )
        self.client.force_login(superutilisateur)

        self.assertEqual(self.client.get(reverse('admin:index')).status_code, 200)
