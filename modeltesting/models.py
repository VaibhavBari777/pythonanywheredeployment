from django.db import models
from django.utils import timezone
# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length =100)
    age = models.IntegerField()
    date = models.DateTimeField(default=timezone.now)
    image = models.ImageField(upload_to = 'passport/')
    
    def __str__(self):
        return self.name   # shows student name in admin & shell