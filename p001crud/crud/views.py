from django.shortcuts import render
from .models import Task
from .forms import TaskForm

# Create your views here.
def task_list_and_create(request):
    form = TaskForm()
    tasks = Task.objects.all() #se reciven todas las tareas

    return render(request, 'task_list.html', {
        'form': form, 
        'tasks': tasks
        })