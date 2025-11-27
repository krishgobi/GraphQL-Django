from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
import datetime


class Book(models.Model):
    """
    Book model representing a book in the library management system.
    """
    title = models.CharField(
        max_length=200,
        help_text="Title of the book"
    )
    
    author = models.CharField(
        max_length=100,
        help_text="Author of the book"
    )
    
    published_year = models.IntegerField(
        validators=[
            MinValueValidator(1000),  # Reasonable minimum year
            MaxValueValidator(datetime.datetime.now().year + 1)  # Up to next year
        ],
        help_text="Year the book was published"
    )
    
    isbn = models.CharField(
        max_length=13,
        unique=True,
        help_text="International Standard Book Number (ISBN)"
    )
    
    copies_available = models.IntegerField(
        default=1,
        validators=[MinValueValidator(0)],
        help_text="Number of copies available in the library"
    )
    
    # Additional fields for better functionality
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['title']
        verbose_name = 'Book'
        verbose_name_plural = 'Books'

    def __str__(self):
        return f"{self.title} by {self.author} ({self.published_year})"

    @property
    def is_available(self):
        """Returns True if the book has available copies."""
        return self.copies_available > 0