# modeltesting/views.py
from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm

# Add a new student
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)  # request.FILES for image
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'modeltesting/add_student.html', {'form': form})

# List all students
def student_list(request):
    students = Student.objects.all().order_by('-date')
    return render(request, 'modeltesting/student_list.html', {'students': students})