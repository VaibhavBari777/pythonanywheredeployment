from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Student

@receiver(post_save, sender=Student)
def student_saved(sender, instance, created, **kwargs):
    if created:
        print(f"New Student Added  → {instance.name}")
    else:
        print(f"Student Updated    → {instance.name}")

@receiver(post_delete, sender=Student)
def student_deleted(sender, instance, **kwargs):
    print(f"Student Deleted    → {instance.name}")