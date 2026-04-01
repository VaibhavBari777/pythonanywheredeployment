# pagination/admin.py
from django.contrib import admin
from .models import Article

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display  = ['title', 'author', 'category', 'created_at']
    search_fields = ['title', 'author']
    list_filter   = ['category']