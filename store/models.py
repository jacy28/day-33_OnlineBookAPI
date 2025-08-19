from django.db import models

# Create your models here.
class Author(models.Model):
    name=models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Category(models.Model):
    name=models.CharField(max_length=200, unique=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    title=models.CharField(max_length=255)
    desc=models.TextField()
    author=models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    category=models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='books')
    price=models.DecimalField(max_digits=10, decimal_places=2)
    rating=models.DecimalField(max_digits=3, decimal_places=2, blank=True, null=True)
    published_date=models.DateField()
    stock=models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title