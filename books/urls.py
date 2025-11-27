from django.urls import path
from . import views

app_name = 'books'

urlpatterns = [
    path('', views.index, name='index'),  # Home page
    path('books/', views.book_list, name='book_list'),  # Book list view
]