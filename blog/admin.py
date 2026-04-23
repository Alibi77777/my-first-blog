from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'price', 'is_available')
    list_filter = ('author', 'is_available')
    search_fields = ('title',)