from django.urls import path

from . import views

urlpatterns = [
    path("", views.get_todos, name="get_todos"),
    path("create/", views.create_todo, name="create_todo"),
    path("<int:pk>/edit/", views.edit_todo, name="edit_todo"),
    path("<int:pk>/delete/", views.delete_todo, name="delete_todo"),
]
