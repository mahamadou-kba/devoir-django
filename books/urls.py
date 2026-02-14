from django.urls import path
from . import views

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),
    path('livres/', views.LivreListView.as_view(), name='livre_list'),
    path('livres/nouveau/', views.LivreCreateView.as_view(), name='livre_create'),
    path('livres/<int:pk>/modifier/', views.LivreUpdateView.as_view(), name='livre_update'),
    path('livres/<int:pk>/supprimer/', views.LivreDeleteView.as_view(), name='livre_delete'),
    
    path('emprunts/', views.EmpruntListView.as_view(), name='emprunt_list'),
    path('emprunts/nouveau/', views.EmpruntCreateView.as_view(), name='emprunt_create'),
    path('emprunts/<int:pk>/modifier/', views.EmpruntUpdateView.as_view(), name='emprunt_update'),
    path('emprunts/<int:pk>/supprimer/', views.EmpruntDeleteView.as_view(), name='emprunt_delete'),
    
    path('auteurs/nouveau/', views.AuthorCreateView.as_view(), name='author_create'),
]
