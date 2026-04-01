# fbvcbv/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('fbv/', views.todo_list,             name='fbv'), # FBV
    path('cbv/', views.TodoList.as_view(),    name='cbv'), # CBV
]