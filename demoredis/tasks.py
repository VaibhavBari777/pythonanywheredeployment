from celery import shared_task
import time

@shared_task
def send_email_task(name, email, message):
    time.sleep(3)  # Simulates sending email
    print(f"Email sent to {email} | Name: {name} | Message: {message}")
    return f"Done - {email}"