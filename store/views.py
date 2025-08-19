from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Author, Category, Book
from .serializers import AuthorSerializer, CategorySerializer, BookSerializer
from .filters import BookFilter
from .pagination import BookPagination

class AuthorViewSet(viewsets.ModelViewSet):
    queryset=Author.objects.all()
    serializer_class=AuthorSerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset=Category.objects.all()
    serializer_class=CategorySerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset=Book.objects.all()
    serializer_class=BookSerializer
    pagination_class=BookPagination
    filter_backends=[SearchFilter, OrderingFilter, DjangoFilterBackend]
    filterset_class=BookFilter
    search_fields=['title', 'author__name']
    order_fields=['rating', 'published_date']
    ordering=["-published_date"]



