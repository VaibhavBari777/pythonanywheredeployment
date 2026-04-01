from django.shortcuts import render
from .forms import ContactForm
from .tasks import send_email_task

def contact_view(request):
    status = None
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            send_email_task.delay(       # ← runs in background
                data['name'],
                data['email'],
                data['message']
            )
            status = "Message sent successfully!"
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form, 'status': status})