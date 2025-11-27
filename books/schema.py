import graphene
from graphene_django import DjangoObjectType
from .models import Book
from django.db.models import Q


class BookType(DjangoObjectType):
    """GraphQL type for Book model."""
    
    class Meta:
        model = Book
        fields = ("id", "title", "author", "published_year", "isbn", "copies_available", "is_available")

    is_available = graphene.Boolean()

    def resolve_is_available(self, info):
        return self.is_available


class Query(graphene.ObjectType):
    """GraphQL queries for books."""
    
    all_books = graphene.List(BookType, description="Get all books")
    book_by_id = graphene.Field(BookType, id=graphene.Int(required=True), description="Get a book by ID")
    search_books = graphene.List(
        BookType,
        title=graphene.String(),
        author=graphene.String(),
        year=graphene.Int(),
        description="Search books by title, author, or year"
    )

    def resolve_all_books(self, info):
        """Return all books ordered by title."""
        return Book.objects.all().order_by('title')

    def resolve_book_by_id(self, info, id):
        """Return a specific book by ID."""
        try:
            return Book.objects.get(id=id)
        except Book.DoesNotExist:
            return None

    def resolve_search_books(self, info, title=None, author=None, year=None):
        """Search books by title, author, or published year."""
        queryset = Book.objects.all()
        
        if title:
            queryset = queryset.filter(title__icontains=title)
        
        if author:
            queryset = queryset.filter(author__icontains=author)
            
        if year:
            queryset = queryset.filter(published_year=year)
            
        return queryset.order_by('title')


class CreateBookMutation(graphene.Mutation):
    """Mutation to create a new book."""
    
    class Arguments:
        title = graphene.String(required=True)
        author = graphene.String(required=True)
        published_year = graphene.Int(required=True)
        isbn = graphene.String(required=True)
        copies_available = graphene.Int()

    book = graphene.Field(BookType)
    ok = graphene.Boolean()
    error = graphene.String()

    def mutate(self, info, title, author, published_year, isbn, copies_available=1):
        """Create a new book."""
        try:
            book = Book.objects.create(
                title=title,
                author=author,
                published_year=published_year,
                isbn=isbn,
                copies_available=copies_available
            )
            return CreateBookMutation(book=book, ok=True)
        except Exception as e:
            return CreateBookMutation(book=None, ok=False, error=str(e))


class UpdateBookMutation(graphene.Mutation):
    """Mutation to update an existing book."""
    
    class Arguments:
        id = graphene.Int(required=True)
        title = graphene.String()
        author = graphene.String()
        published_year = graphene.Int()
        isbn = graphene.String()
        copies_available = graphene.Int()

    book = graphene.Field(BookType)
    ok = graphene.Boolean()
    error = graphene.String()

    def mutate(self, info, id, title=None, author=None, published_year=None, isbn=None, copies_available=None):
        """Update an existing book."""
        try:
            book = Book.objects.get(id=id)
            
            if title is not None:
                book.title = title
            if author is not None:
                book.author = author
            if published_year is not None:
                book.published_year = published_year
            if isbn is not None:
                book.isbn = isbn
            if copies_available is not None:
                book.copies_available = copies_available
                
            book.save()
            return UpdateBookMutation(book=book, ok=True)
        except Book.DoesNotExist:
            return UpdateBookMutation(book=None, ok=False, error="Book not found")
        except Exception as e:
            return UpdateBookMutation(book=None, ok=False, error=str(e))


class DeleteBookMutation(graphene.Mutation):
    """Mutation to delete a book."""
    
    class Arguments:
        id = graphene.Int(required=True)

    ok = graphene.Boolean()
    error = graphene.String()

    def mutate(self, info, id):
        """Delete a book."""
        try:
            book = Book.objects.get(id=id)
            book.delete()
            return DeleteBookMutation(ok=True)
        except Book.DoesNotExist:
            return DeleteBookMutation(ok=False, error="Book not found")
        except Exception as e:
            return DeleteBookMutation(ok=False, error=str(e))


class Mutation(graphene.ObjectType):
    """Root mutation object."""
    
    create_book = CreateBookMutation.Field()
    update_book = UpdateBookMutation.Field()
    delete_book = DeleteBookMutation.Field()


# Export schema components
schema = graphene.Schema(query=Query, mutation=Mutation)