from django_filters import rest_framework as filters
from .models import Book



class BookFilter(filters.FilterSet):
    category=filters.CharFilter(field_name='category__name', lookup_expr='icontains')
    author=filters.CharFilter(field_name='author__name', lookup_expr='icontains')
    min_price=filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price=filters.NumberFilter(field_name='price', lookup_expr='lte')

    class Meta:
        model=Book
        fields=["category", "author", "min_price", "max_price"]
