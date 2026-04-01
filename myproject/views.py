from django.http import HttpResponse
from django.shortcuts import render

def home(req):
    return HttpResponse("Hello world you are at django")

def about(req):
    return HttpResponse("this is about")

def contact(req):
    return HttpResponse("contact us for queries ")

def form(request):
    return render(request, 'index.html')


# from django.core.mail import send_mail

# send_mail(
#     subject='Hello from Django',
#     message='This is a test email.',
#     from_email='vaibhavbari77@gmail.com',
#     recipient_list=['vaibhavbari999@gmail.com'],
#     fail_silently=False,
# )