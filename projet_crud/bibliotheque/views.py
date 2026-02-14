from django.shortcuts import render, get_object_or_404, redirect
from .models import Livre
from .forms import LivreForm
from django.core.paginator import Paginator

# Create
def ajouter_livre(request):
    if request.method == "POST":
        form = LivreForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_livres')
    else:
        form = LivreForm()
    return render(request, 'bibliotheque/ajouter_livre.html', {'form': form})

# Read + Pagination
def liste_livres(request):
    livres = Livre.objects.all()
    paginator = Paginator(livres, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'bibliotheque/liste_livres.html', {'page_obj': page_obj})

# Update
def modifier_livre(request, id):
    livre = get_object_or_404(Livre, id=id)
    if request.method == "POST":
        form = LivreForm(request.POST, instance=livre)
        if form.is_valid():
            form.save()
            return redirect('liste_livres')
    else:
        form = LivreForm(instance=livre)
    return render(request, 'bibliotheque/modifier_livre.html', {'form': form})

# Delete
def supprimer_livre(request, id):
    livre = get_object_or_404(Livre, id=id)
    if request.method == "POST":
        livre.delete()
        return redirect('liste_livres')
    return render(request, 'bibliotheque/supprimer_livre.html', {'livre': livre})

from .models import Livre, Emprunt
from .forms import LivreForm, EmpruntForm

# Liste des emprunts
def liste_emprunts(request):
    emprunts = Emprunt.objects.all()
    return render(request, 'bibliotheque/liste_emprunts.html', {'emprunts': emprunts})

# Ajouter un emprunt
def ajouter_emprunt(request):
    if request.method == "POST":
        form = EmpruntForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_emprunts')
    else:
        form = EmpruntForm()
    return render(request, 'bibliotheque/ajouter_emprunt.html', {'form': form})

# Modifier un emprunt
def modifier_emprunt(request, id):
    emprunt = get_object_or_404(Emprunt, id=id)
    if request.method == "POST":
        form = EmpruntForm(request.POST, instance=emprunt)
        if form.is_valid():
            form.save()
            return redirect('liste_emprunts')
    else:
        form = EmpruntForm(instance=emprunt)
    return render(request, 'bibliotheque/modifier_emprunt.html', {'form': form})

# Supprimer un emprunt
def supprimer_emprunt(request, id):
    emprunt = get_object_or_404(Emprunt, id=id)
    if request.method == "POST":
        emprunt.delete()
        return redirect('liste_emprunts')
    return render(request, 'bibliotheque/supprimer_emprunt.html', {'emprunt': emprunt})
