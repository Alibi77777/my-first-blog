from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)   # Название книги
    author = models.CharField(max_length=100)  # Автор
    price = models.IntegerField()              # Цена
    published_date = models.DateField()        # Дата публикации
    is_available = models.BooleanField(default=True)  # В наличии

    def __str__(self):
        return self.title