from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, TemplateView
from django.db.models import Count, Q
from .models import Author, Livre, Emprunt
from .forms import AuthorForm, LivreForm, EmpruntForm

class DashboardView(TemplateView):
    template_name = 'books/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Total books
        context['total_livres'] = Livre.objects.count()

        # Livres Dispo: Livres qui n'ont pas d'emprunt en cours (dateRetour is null)
        # Strategy: Get books with unreturned loans and exclude them.
        unreturned_loans = Emprunt.objects.filter(dateRetour__isnull=True).values_list('livre_id', flat=True)
        context['livres_dispo_count'] = Livre.objects.exclude(id__in=unreturned_loans).count()

        # Auteur qui a publié le plus de livre
        top_author = Author.objects.annotate(num_books=Count('livres')).order_by('-num_books').first()
        context['top_author'] = top_author

        return context

# Livre CRUD
class LivreListView(ListView):
    model = Livre
    template_name = 'books/livre_list.html'
    context_object_name = 'livres'
    paginate_by = 5

class LivreCreateView(CreateView):
    model = Livre
    form_class = LivreForm
    template_name = 'books/livre_form.html'
    success_url = reverse_lazy('livre_list')

class LivreUpdateView(UpdateView):
    model = Livre
    form_class = LivreForm
    template_name = 'books/livre_form.html'
    success_url = reverse_lazy('livre_list')

class LivreDeleteView(DeleteView):
    model = Livre
    template_name = 'books/livre_confirm_delete.html'
    success_url = reverse_lazy('livre_list')

# Emprunt CRUD
class EmpruntListView(ListView):
    model = Emprunt
    template_name = 'books/emprunt_list.html'
    context_object_name = 'emprunts'
    paginate_by = 5
    
class EmpruntCreateView(CreateView):
    model = Emprunt
    form_class = EmpruntForm
    template_name = 'books/emprunt_form.html'
    success_url = reverse_lazy('emprunt_list')

class EmpruntUpdateView(UpdateView):
    model = Emprunt
    form_class = EmpruntForm
    template_name = 'books/emprunt_form.html'
    success_url = reverse_lazy('emprunt_list')

class EmpruntDeleteView(DeleteView):
    model = Emprunt
    template_name = 'books/emprunt_confirm_delete.html'
    success_url = reverse_lazy('emprunt_list')

# Author CRUD (Simplified for better UX)
class AuthorCreateView(CreateView):
    model = Author
    form_class = AuthorForm
    template_name = 'books/author_form.html'
    success_url = reverse_lazy('livre_create')
