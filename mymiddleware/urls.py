from django.urls import path
from . import views

urlpatterns = [
    path('simple/', views.home,      name='simple_home'),
    path('logs/',   views.show_logs, name='show_logs'),   # add this
]