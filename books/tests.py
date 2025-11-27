# Library Management System Tests
from django.test import TestCase, Client
from django.urls import reverse
from .models import Book
import json


class BookModelTest(TestCase):
    """Test cases for the Book model."""
    
    def setUp(self):
        self.book = Book.objects.create(
            title="Test Book",
            author="Test Author", 
            published_year=2023,
            isbn="1234567890123",
            copies_available=5
        )
    
    def test_book_creation(self):
        """Test that a book can be created properly."""
        self.assertEqual(self.book.title, "Test Book")
        self.assertEqual(self.book.author, "Test Author")
        self.assertEqual(self.book.published_year, 2023)
        self.assertEqual(self.book.isbn, "1234567890123")
        self.assertEqual(self.book.copies_available, 5)
        self.assertTrue(self.book.is_available)
    
    def test_book_str_method(self):
        """Test the string representation of a book."""
        expected = "Test Book by Test Author (2023)"
        self.assertEqual(str(self.book), expected)
    
    def test_is_available_property(self):
        """Test the is_available property."""
        self.assertTrue(self.book.is_available)
        
        # Test when no copies available
        self.book.copies_available = 0
        self.book.save()
        self.assertFalse(self.book.is_available)


class BookViewTest(TestCase):
    """Test cases for book views."""
    
    def setUp(self):
        self.client = Client()
        self.book = Book.objects.create(
            title="Test Book",
            author="Test Author",
            published_year=2023,
            isbn="1234567890123",
            copies_available=3
        )
    
    def test_index_view(self):
        """Test the index view renders correctly."""
        response = self.client.get(reverse('books:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Library Management System')
    
    def test_book_list_api_view(self):
        """Test the book list API view."""
        response = self.client.get(reverse('books:book_list'))
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.content)
        self.assertIn('books', data)
        self.assertIn('total_count', data)
        self.assertEqual(data['total_count'], 1)
        self.assertEqual(data['books'][0]['title'], 'Test Book')


class GraphQLTest(TestCase):
    """Test cases for GraphQL functionality."""
    
    def setUp(self):
        self.client = Client()
        self.book = Book.objects.create(
            title="GraphQL Test Book",
            author="GraphQL Author",
            published_year=2023,
            isbn="9876543210987",
            copies_available=2
        )
    
    def test_all_books_query(self):
        """Test the allBooks GraphQL query."""
        query = """
        query {
            allBooks {
                id
                title
                author
                publishedYear
                isbn
                copiesAvailable
                isAvailable
            }
        }
        """
        
        response = self.client.post('/graphql/', {
            'query': query
        }, content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertIn('data', data)
        self.assertIn('allBooks', data['data'])
        self.assertEqual(len(data['data']['allBooks']), 1)
    
    def test_book_by_id_query(self):
        """Test the bookById GraphQL query."""
        query = """
        query($id: Int!) {
            bookById(id: $id) {
                id
                title
                author
            }
        }
        """
        
        response = self.client.post('/graphql/', {
            'query': query,
            'variables': {'id': self.book.id}
        }, content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertIn('data', data)
        self.assertIn('bookById', data['data'])
        self.assertEqual(data['data']['bookById']['title'], 'GraphQL Test Book')