from django.test import TestCase

class HomeViewTest(TestCase):
    
    @classmethod
    def setUpTestData(cls):
        pass
    
    def test_view_url_exists_at_desired_location(self):
        response = self.client.get('/catalog/')
        self.assertEqual(response.status_code, 200)


from catalog.models import Author, User

class AuthorListViewTest(TestCase):
    
    @classmethod
    def setUpTestData(cls):
        # Create user, since page is login-restricted
        test_user1 = User.objects.create_user (username='user1', password='1X<ISRUkw+tuK')
        test_user1.save()
    
    def test_view_url_exists_at_desired_location(self):
        login = self.client.login(username='user1', password='1X<ISRUkw+tuK')
        response = self.client.get('/catalog/authors/')
        self.assertEqual(str(response.context['user']),'user1')
        self.assertEqual(response.status_code, 200) 
        
    def test_view_url_exists_at_desired_location_nologin(self):
        #login = self.client.login(username='user1', password='1X<ISRUkw+tuK')
        response = self.client.get('/catalog/authors/')
        #self.assertEqual(str(response.context['user']),'user1')
        self.assertEqual(response.status_code, 302) 
        
import datetime
from django.urls import reverse
from catalog.models import BookInstance, Book, Genre, Language
from django.contrib.auth.models import Permission

class RenewBookInstancesViewTest(TestCase):
    # Setup, test-based
    def setUp(self):
        # Create 2 users, one with permission and one without
        test_user1 = User.objects.create_user(
            username='user1', password='1X<ISRUkw+tuK')
        test_user1.save()
        
        test_user2 = User.objects.create_user(
            username='user2', password='2HJ1vRV0Z&3iD')
        test_user2.save()
        permission = Permission.objects.get(name= 'Set book as returned')
        test_user2.user_permissions.add(permission)
        test_user2.save()
        
        # Create a book
        test_author = Author.objects.create(first_name='John', last_name='Smith')
        test_genre = Genre.objects.create(name='Fantasy')
        test_language = Language.objects.create(name='English')
        test_book = Book.objects.create(title='Book Title',
                                        summary='My book summary',
                                        isbn='ABCDEFG',
                                        author=test_author,
                                        language=test_language,
                                        genre=test_genre)
        test_book.save()
        
        # Create two BookInstance objects
        return_date = datetime.date.today() + datetime.timedelta(days=5)
        self.test_bookinstance1 = BookInstance.objects.create(
                                book=test_book,
                                imprint='Imprint, 2016',
                                due_back=return_date,
                                borrower=test_user1,
                                status='o')
        self.test_bookinstance2 = BookInstance.objects.create(
            book=test_book,
            imprint='Imprint, 2019',
            due_back=return_date,
            borrower=test_user2,
            status='o') 
        
        def test_403_if_logged_in_but_no_permission(self):
            login = self.client.login (username='user1',
                                       password='1X<ISRUkw+tuK')
            response = self.client.get (reverse('renew-book-librarian',
                                        kwargs={'pk': self.test_bookinstance1.pk}))
            self.assertEqual(response.status_code, 403) 
            
        def test_ok_logged_in_librarian_borrowed_book(self):
            login = self.client.login (username='user2',
                                       password='2HJ1vRV0Z&3iD')
            response = self.client.get (reverse('renew-book-librarian',
                                                kwargs={'pk': self.test_bookinstance2.pk}))
            self.assertEqual(response.status_code, 200)