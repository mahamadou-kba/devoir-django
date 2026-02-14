from django.test import TestCase
from .models import Author, Livre, Emprunt
import datetime

class LibraryLogicTest(TestCase):
    def setUp(self):
        self.author1 = Author.objects.create(nom="Victor Hugo")
        self.author2 = Author.objects.create(nom="Albert Camus")
        
        self.livre1 = Livre.objects.create(titre="Les Misérables", auteur=self.author1, isbn="1234567890123")
        self.livre2 = Livre.objects.create(titre="Notre-Dame de Paris", auteur=self.author1, isbn="1234567890124")
        self.livre3 = Livre.objects.create(titre="L'Étranger", auteur=self.author2, isbn="1234567890125")

    def test_statistics_logic(self):
        # Initial: 3 books, 3 dispo, top author is Hugo
        self.assertEqual(Livre.objects.count(), 3)
        
        # Livres Dispo logic check
        unreturned_loans = Emprunt.objects.filter(dateRetour__isnull=True).values_list('livre_id', flat=True)
        dispo_count = Livre.objects.exclude(id__in=unreturned_loans).count()
        self.assertEqual(dispo_count, 3)

        # Create an emprunt
        loan = Emprunt.objects.create(livre=self.livre1, dateEmprunt=datetime.date.today())
        
        # Recalculate dispo - should be 2
        unreturned_loans = Emprunt.objects.filter(dateRetour__isnull=True).values_list('livre_id', flat=True)
        dispo_count = Livre.objects.exclude(id__in=unreturned_loans).count()
        self.assertEqual(dispo_count, 2)

        # Return the loan
        loan.dateRetour = datetime.date.today()
        loan.save()
        
        # Recalculate dispo - should be 3
        unreturned_loans = Emprunt.objects.filter(dateRetour__isnull=True).values_list('livre_id', flat=True)
        dispo_count = Livre.objects.exclude(id__in=unreturned_loans).count()
        self.assertEqual(dispo_count, 3)

    def test_top_author_logic(self):
        from django.db.models import Count
        top_author = Author.objects.annotate(num_books=Count('livres')).order_by('-num_books').first()
        self.assertEqual(top_author.nom, "Victor Hugo")
        self.assertEqual(top_author.num_books, 2)
        
        # Add more books for Camus
        Livre.objects.create(titre="La Peste", auteur=self.author2, isbn="1234567890126")
        Livre.objects.create(titre="Le Mythe de Sisyphe", auteur=self.author2, isbn="1234567890127")
        
        top_author = Author.objects.annotate(num_books=Count('livres')).order_by('-num_books').first()
        self.assertEqual(top_author.nom, "Albert Camus")
        self.assertEqual(top_author.num_books, 3)
