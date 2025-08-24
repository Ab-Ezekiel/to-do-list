from django.shortcuts import render, redirect
from .models import Task, Category
from .forms import TaskForm, RegisterForm
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Log in the user immediately
            return redirect('to_do_app:login')  # Change 'task-list' to your homepage name
    else:
        form = RegisterForm()
    return render(request, 'auth/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('to_do_app:task_list')
        else:
            messages.error(request, "Invalid credentials")
    return render(request, 'auth/login.html')

def logout_view(request):
    logout(request)
    return redirect('to_do_app:login')

@login_required
def task_list(request):
    search_query = request.GET.get('search', '')
    
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    
    form = TaskForm()
    
    # Search functionality
    if search_query:
        tasks = tasks.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    category_id = request.GET.get('category')
    priority = request.GET.get('priority')
    status = request.GET.get('status', 'all')
    sort_by = request.GET.get('sort_by')
    
    # Filter by category if selected
    if category_id:
        tasks = tasks.filter(category_id=category_id)
        
    # Filter tasks based on status
    if status == 'completed':
        tasks = tasks.filter(completed=True)
    elif status == 'pending':
        tasks = tasks.filter(completed=False)
        
    # Filter by priority if selected
    if priority:
        tasks = tasks.filter(priority=priority)
      
    # Sort tasks based on selected criteria
    # Default sorting is by created_at in descending order  
    if sort_by == 'newest':
        tasks = tasks.order_by('-created_at')
    elif sort_by == 'oldest':
        tasks = tasks.order_by('created_at')
    elif sort_by == 'high - low':
        tasks = tasks.order_by('-priority')
    elif sort_by == 'low - high':
        tasks = tasks.order_by('priority')
            
    # Pagination
    paginator = Paginator(tasks, 2) # 2 tasks per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Handle form submission for creating a new task
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('to_do_app:task_list')

        
    categories = Category.objects.all()
    
    context = {
        'tasks': tasks,
        'form': form,
        'categories': categories,
        'selected_category': category_id,
        'selected_status': status,
        'selected_priority': priority,
        'selected_sort_by': sort_by,
        'page_obj': page_obj, 
        'search_query': search_query                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           
    }
    
    return render(request, 'to_do_list/task_list.html', context)

def task_delete(request, pk):
    task = Task.objects.get(id=pk)
    task.delete()
    return redirect('to_do_app:task_list')

def task_complete(request, pk):
    task = Task.objects.get(id=pk)
    task.completed = not task.completed
    task.save()
    return redirect('to_do_app:task_list')

def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    form = TaskForm(request.POST or None, instance=task)
    
    if form.is_valid():
        form.save()
        messages.success(request, 'Task updated successfully!')
        return redirect('to_do_app:task_list')
    return render(request, 'to_do_list/task_edit.html', {'form':form, 'task': task})


'''
def task_update(request, pk):
    task = Task.objects.get(id=pk)
    form = TaskForm(instance=task)
    if request.method == 'POST':
        form = TaskForm(request.POST, isinstance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    return render(request, 'to_do_list/task_update.html', {'form': form, 'task': task})

'''

# Create your views here.
