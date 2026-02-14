"""
URL configuration for projet_crud project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from bibliotheque import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.liste_livres, name='accueil'),
    path('livres/', views.liste_livres, name='liste_livres'),
    path('livres/ajouter/', views.ajouter_livre, name='ajouter_livre'),
    path('livres/modifier/<int:id>/', views.modifier_livre, name='modifier_livre'),
    path('livres/supprimer/<int:id>/', views.supprimer_livre, name='supprimer_livre'),
    # Emprunts
path('emprunts/', views.liste_emprunts, name='liste_emprunts'),
path('emprunts/ajouter/', views.ajouter_emprunt, name='ajouter_emprunt'),
path('emprunts/modifier/<int:id>/', views.modifier_emprunt, name='modifier_emprunt'),
path('emprunts/supprimer/<int:id>/', views.supprimer_emprunt, name='supprimer_emprunt'),

]

