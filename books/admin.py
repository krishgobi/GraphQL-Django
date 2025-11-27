from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_year', 'isbn', 'copies_available', 'is_available')
    list_filter = ('published_year', 'author')
    search_fields = ('title', 'author', 'isbn')
    ordering = ('title',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Book Information', {
            'fields': ('title', 'author', 'published_year', 'isbn')
        }),
        ('Availability', {
            'fields': ('copies_available',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )