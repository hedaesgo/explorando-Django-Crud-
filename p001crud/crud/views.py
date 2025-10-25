from django.shortcuts import render, redirect
from .models import Task
from .forms import TaskForm

# Create your views here.
def task_list_and_create(request):

    if request.method == 'POST': #si el metodo es post
        form = TaskForm(request.POST)  #se instancia el formulario con los datos recibidos
        if form.is_valid(): #si el formulario es valido
            form.save() #se guarda el formulario en la base de datos
            return redirect('crud:crud_list') #redirecciona a la misma vista para ver la lista actualizada
    else:
        form = TaskForm() #si no es post
    #tasks = Task.objects.all() #se reciven todas las tareas sin importar si estan completas o no
    complete_tasks = Task.objects.filter(is_completed=True)
    incomplete_tasks = Task.objects.filter(is_completed=False)

    return render(request, 'task_list.html', {  #template a renderizar
        'form': form,# formulario 
        #'tasks': tasks # lista de tareas todas las tareas
        'complete_tasks':complete_tasks,
        'incomplete_tasks':incomplete_tasks
        })