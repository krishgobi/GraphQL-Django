from django.core.management.base import BaseCommand
from books.models import Book


class Command(BaseCommand):
    help = 'Create sample books for testing the library system'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing books before creating samples',
        )

    def handle(self, *args, **options):
        if options['clear']:
            Book.objects.all().delete()
            self.stdout.write(
                self.style.WARNING('Cleared all existing books.')
            )

        # Sample books data
        sample_books = [
            {
                'title': 'The Great Gatsby',
                'author': 'F. Scott Fitzgerald',
                'published_year': 1925,
                'isbn': '9780743273565',
                'copies_available': 3
            },
            {
                'title': 'To Kill a Mockingbird',
                'author': 'Harper Lee',
                'published_year': 1960,
                'isbn': '9780061120084',
                'copies_available': 5
            },
            {
                'title': '1984',
                'author': 'George Orwell',
                'published_year': 1949,
                'isbn': '9780452284234',
                'copies_available': 2
            },
            {
                'title': 'Pride and Prejudice',
                'author': 'Jane Austen',
                'published_year': 1813,
                'isbn': '9780141439518',
                'copies_available': 4
            },
            {
                'title': 'The Catcher in the Rye',
                'author': 'J.D. Salinger',
                'published_year': 1951,
                'isbn': '9780316769488',
                'copies_available': 1
            },
            {
                'title': 'Harry Potter and the Philosopher\'s Stone',
                'author': 'J.K. Rowling',
                'published_year': 1997,
                'isbn': '9780747532699',
                'copies_available': 7
            },
            {
                'title': 'The Lord of the Rings',
                'author': 'J.R.R. Tolkien',
                'published_year': 1954,
                'isbn': '9780544003415',
                'copies_available': 3
            },
            {
                'title': 'Animal Farm',
                'author': 'George Orwell',
                'published_year': 1945,
                'isbn': '9780452284240',
                'copies_available': 2
            },
            {
                'title': 'Brave New World',
                'author': 'Aldous Huxley',
                'published_year': 1932,
                'isbn': '9780060850524',
                'copies_available': 3
            },
            {
                'title': 'The Hobbit',
                'author': 'J.R.R. Tolkien',
                'published_year': 1937,
                'isbn': '9780547928227',
                'copies_available': 4
            },
            {
                'title': 'Fahrenheit 451',
                'author': 'Ray Bradbury',
                'published_year': 1953,
                'isbn': '9781451673319',
                'copies_available': 2
            },
            {
                'title': 'Jane Eyre',
                'author': 'Charlotte Brontë',
                'published_year': 1847,
                'isbn': '9780141441146',
                'copies_available': 3
            }
        ]

        created_count = 0
        for book_data in sample_books:
            book, created = Book.objects.get_or_create(
                isbn=book_data['isbn'],
                defaults=book_data
            )
            if created:
                created_count += 1
                self.stdout.write(f'Created: {book.title} by {book.author}')
            else:
                self.stdout.write(f'Already exists: {book.title}')

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created {created_count} new books. '
                f'Total books in database: {Book.objects.count()}'
            )
        )