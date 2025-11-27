from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie
from .models import Book


@ensure_csrf_cookie
def index(request):
    """
    Main index view that renders the library management interface.
    Ensures CSRF cookie is set for GraphQL requests.
    """
    return render(request, 'books/index.html')


def book_list(request):
    """
    API view that returns all books as JSON (alternative to GraphQL).
    This can be useful for traditional REST API access.
    """
    books = Book.objects.all()
    books_data = []
    
    for book in books:
        books_data.append({
            'id': book.id,
            'title': book.title,
            'author': book.author,
            'published_year': book.published_year,
            'isbn': book.isbn,
            'copies_available': book.copies_available,
            'is_available': book.is_available,
            'created_at': book.created_at.isoformat() if book.created_at else None,
        })
    
    return JsonResponse({
        'books': books_data,
        'total_count': len(books_data)
    })