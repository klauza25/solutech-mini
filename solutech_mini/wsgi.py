"""Configuration WSGI du projet Solutech Mini."""
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'solutech_mini.settings')
application = get_wsgi_application()
