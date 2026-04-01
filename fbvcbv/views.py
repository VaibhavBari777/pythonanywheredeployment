from django.shortcuts import render

# Create your views here.
# fbvcbv/views.py
from django.shortcuts import render
from .models import Todo

# simple function — you control everything manually
def todo_list(request):
    todos = Todo.objects.all()
    return render(request, 'todo_list.html', {'todos': todos})

# fbvcbv/views.py
from django.views.generic import ListView
from .models import Todo

# Django handles everything automatically
class TodoList(ListView):
    model               = Todo
    template_name       = 'todo_list.html'
    context_object_name = 'todos'