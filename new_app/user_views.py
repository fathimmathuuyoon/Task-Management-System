from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render, redirect

from new_app.filters import TaskFilter
from new_app.forms import TaskForm
from new_app.models import Task


@login_required(login_url='login_view')
def user_base(request):
    return render(request,'user/user_base.html')


@login_required(login_url='login_view')
def view_tasks(request):
    tasks = Task.objects.filter(user=request.user)
    taskFilter = TaskFilter(request.GET, queryset=tasks)
    tasks = taskFilter.qs
    paginator = Paginator(tasks, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    context = {
        'tasks': page_obj,
        'taskFilter': taskFilter
    }
    return render(request,"user/view_tasks.html",context)

@login_required(login_url='login_view')
def add_task(request):

    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.user = request.user
            data.save()
            return redirect("view_tasks")
    else:
        form = TaskForm()

    return render(request, "user/add_task.html", {"form": form})


@login_required(login_url='login_view')
def edit_task(request, id):
    task = Task.objects.get(id=id, user=request.user)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            # Pass the task.id to redirect
            return redirect('task_details', id=task.id)
    else:
        form = TaskForm(instance=task)
    return render(request, "user/edit_task.html", {"form": form})

@login_required(login_url='login_view')
def delete_task(request,id):
    data = Task.objects.get(id=id)
    data.delete()
    return redirect('view_tasks')

@login_required(login_url='login_view')
def task_details(request, id):
    task = Task.objects.get(id=id, user=request.user)
    return render(request, "user/task_details.html", {"task": task})
