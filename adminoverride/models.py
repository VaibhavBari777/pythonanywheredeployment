from django.db import models

# Model WITHOUT admin override
class SimpleHotel(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    price = models.IntegerField()

    def __str__(self):
        return self.name


# Model WITH admin override
class AdvancedHotel(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    price = models.IntegerField()
    available_rooms = models.IntegerField()

    def __str__(self):
        return self.name