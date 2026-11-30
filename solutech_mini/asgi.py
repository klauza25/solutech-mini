"""Configuration ASGI du projet Solutech Mini."""
import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'solutech_mini.settings')
application = get_asgi_application()
