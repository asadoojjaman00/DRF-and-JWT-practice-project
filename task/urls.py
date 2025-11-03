from django.urls import path
from .views import TodoView,TodoUpdate,indexTodo


urlpatterns = [
    path('todo/', TodoView, name= 'todo-list'),
    path('todo/<int:pk>/', TodoUpdate , name="update-todo"),
    path('todo-details/<int:pk>/', indexTodo, name='todo-details'),
]
