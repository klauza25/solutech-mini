# Solutech Mini — version web

Petit projet Django autonome : une version web minimaliste, sans modèle financier, sans
import de classeurs et sans écriture dans une base de production externe. Il ne remplace
pas `academy` : il sert de socle léger pour un espace Solutech connecté.

## Ce que contient la première version

- page d’accueil publique ;
- connexion / déconnexion avec les comptes Django ;
- espace personnel protégé (`/espace/`) ;
- lien discret vers l’administration Django pour les comptes `is_superuser` ;
- interface responsive, sans dépendance JavaScript ni Tailwind.

Aucun montant n’est calculé ou affiché : cette version ne gère ni mensualités, ni frais,
ni solde.

## Démarrage en local

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

Ouvrir ensuite <http://127.0.0.1:8000/>. Le `migrate` ci-dessus ne concerne que la base
locale `db.sqlite3` de ce dépôt ; elle est ignorée par Git.

## Tests

Les tests utilisent la base de test Django, jamais `db.sqlite3` :

```powershell
.\.venv\Scripts\python.exe manage.py test
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
```

## Réglages

Les valeurs sensibles sont lues dans l’environnement :

| Variable | Rôle |
| --- | --- |
| `SOLUTECH_MINI_SECRET_KEY` | clé secrète Django, à fournir en production |
| `SOLUTECH_MINI_DEBUG` | `1` en développement, `0` en production |
| `SOLUTECH_MINI_ALLOWED_HOSTS` | noms d’hôte autorisés, séparés par des virgules |

En production, fournir au minimum une clé secrète propre, `DEBUG=0` et le domaine exact
dans `SOLUTECH_MINI_ALLOWED_HOSTS`.
