"""Routes racines : administration Django et espace web minimal."""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('mini.urls')),
]
