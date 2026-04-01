# modeltesting/admin.py

from django.contrib import admin   # ← must have this line
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display  = ['name', 'age', 'date']
    search_fields = ['name']