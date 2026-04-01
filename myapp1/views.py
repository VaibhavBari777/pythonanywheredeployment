from django.shortcuts import render

# Create your views here.
def all_chai(req):
    return render(req ,'myapp1/all_chai.html')