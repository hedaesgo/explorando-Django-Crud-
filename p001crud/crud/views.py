from django.shortcuts import render, redirect, get_object_or_404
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

def update_task(request, task_id):
    if request.method == 'POST':
        task = Task.objects.get(id=task_id) #se obtiene la tarea por su id
        task.is_completed = not task.is_completed #cambia el estado de la tarea
        task.save() #se guarda el cambio en la base de datos
        return redirect('crud:crud_list') #redirecciona a la lista de tareas
    
def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    initial_data = {
        'title': task.title, 
        'description': task.description
        }
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('crud:crud_list') #redirecciona a la lista de tareas
    else:
        form = TaskForm(instance=task, initial=initial_data)
    
    return render(request, 'edit_task.html', {'form': form, 'task': task})#template a renderizar

def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        task.delete()
        return redirect('crud:crud_list')
    return render(request, 'delete_task.html', {'task': task})




