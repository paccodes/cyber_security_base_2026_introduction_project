import logging

from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .forms import TodoForm
from .models import Todo

# logger = logging.getLogger("todos.security")


# Create your views here.
@login_required
def get_todos(request):
    todos = Todo.objects.filter(user=request.user)

    return render(request, "todos/todo_list.html", {"todos": todos})


@login_required
def search_todos(request):
    query = request.GET.get("query", "")
    todos = Todo.objects.raw(f"SELECT * FROM todos_todo WHERE title LIKE '%{query}%'")
    # todos = Todo.objects.filter(user=request.user, title__icontains=query)

    return render(request, "todos/todo_list.html", {"todos": todos})


@csrf_exempt
@login_required
def create_todo(request):
    if request.method == "POST":
        form = TodoForm(request.POST)

        if form.is_valid():
            todo = form.save(commit=False)
            todo.user = request.user
            todo.save()

            return redirect("get_todos")

    else:
        form = TodoForm()

    return render(request, "todos/todo_form.html", {"form": form})


@login_required
def edit_todo(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    # todo = get_object_or_404(Todo, pk=pk, user=request.user)

    if request.method == "POST":
        form = TodoForm(request.POST, instance=todo)

        if form.is_valid():
            form.save()

            return redirect("get_todos")

    else:
        form = TodoForm(instance=todo)

    return render(request, "todos/todo_form.html", {"form": form, "todo": todo})


@login_required
@require_POST
def delete_todo(request, pk):
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    # try:
    #    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    # except Http404:
    #    username = request.user.username
    #    logger.warning(f"User {username} attempted to delete todo with ID {pk}")
    #    raise
    todo.delete()

    return redirect("get_todos")
