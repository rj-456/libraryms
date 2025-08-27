# Create your models here.

# bookapp/models.py

from django.db import models
from django.utils import timezone

class BookRecord(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique=True) # Ensures ISBN is unique
    published_date = models.DateField()
    genre = models.CharField(max_length=50)
    date_added = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title