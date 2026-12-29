
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.utils import timezone
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import Task, Category, Person
from .forms import TaskForm


# HELPER FUNCTION: ADD NEW ASSIGNEE
def add_new_assignee(form, task):

    name = form.cleaned_data.get('new_assignee', '').strip()

    if name:

        person, created = Person.objects.get_or_create(
            name=name
        )

        task.assignees.add(person)


# DASHBOARD
def dashboard(request):

    total_tasks = Task.objects.count()

    todo_count = Task.objects.filter(
        status=Task.Status.TODO
    ).count()

    progress_count = Task.objects.filter(
        status=Task.Status.IN_PROGRESS
    ).count()

    completed_count = Task.objects.filter(
        status=Task.Status.COMPLETED
    ).count()

    context = {
        'total_tasks': total_tasks,
        'todo_count': todo_count,
        'progress_count': progress_count,
        'completed_count': completed_count,
    }

    return render(
        request,
        'tasks/dashboard.html',
        context
    )



# TASK LIST + SEARCH + FILTER + PAGINATION
def task_list(request):

    tasks = Task.objects.all().order_by('id')

    search_query = request.GET.get('search', '').strip()
    status_query = request.GET.get('status', '')
    priority_query = request.GET.get('priority', '')
    category_query = request.GET.get('category', '')
    assignee_query = request.GET.get('assignee', '')

    # SEARCH
    if search_query:
        tasks = tasks.filter(
            title__icontains=search_query
        )

    # STATUS FILTER
    valid_statuses = Task.Status.values

    if status_query in valid_statuses:
        tasks = tasks.filter(
            status=status_query
        )

    # PRIORITY FILTER
    valid_priorities = Task.Priority.values

    if priority_query in valid_priorities:
        tasks = tasks.filter(
            priority=priority_query
        )

    # CATEGORY FILTER
    if category_query.isdigit():
        tasks = tasks.filter(
            category_id=int(category_query)
        )

    # ASSIGNEE FILTER
    if assignee_query.isdigit():
        tasks = tasks.filter(
            assignees__id=int(assignee_query)
        ).distinct()

    # GET ALL CATEGORIES
    categories = Category.objects.all().order_by('name')

    # GET ONLY ASSIGNED TEAM MEMBERS
    assigned_person_ids = Task.objects.filter(
        assignees__isnull=False
    ).values_list(
        'assignees__id',
        flat=True
    ).distinct()

    assignees = Person.objects.filter(
        id__in=assigned_person_ids
    ).order_by('name')

    # PAGINATION
    paginator = Paginator(tasks, 5)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,

        'search_query': search_query,
        'status_query': status_query,
        'priority_query': priority_query,
        'category_query': category_query,
        'assignee_query': assignee_query,

        'status_choices': Task.Status.choices,
        'priority_choices': Task.Priority.choices,

        'categories': categories,
        'assignees': assignees,
    }

    return render(
        request,
        'tasks/task_list.html',
        context
    )



# CREATE TASK
def task_create(request):

    if request.method == 'POST':

        form = TaskForm(request.POST)

        if form.is_valid():

            task = form.save(commit=False)

            if task.status == Task.Status.COMPLETED:
                task.completed_at = timezone.now()

            task.save()

            # SAVE SELECTED MANY-TO-MANY ASSIGNEES
            form.save_m2m()

            # ADD NEW ASSIGNEE
            add_new_assignee(form, task)

            messages.success(
                request,
                'Task created successfully!'
            )

            return redirect('tasks:task_list')

    else:
        form = TaskForm()

    return render(
        request,
        'tasks/task_form.html',
        {
            'form': form,
            'page_title': 'Create New Task',
        }
    )


# UPDATE TASK
def task_update(request, pk):

    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':

        old_status = task.status

        form = TaskForm(
            request.POST,
            instance=task
        )

        if form.is_valid():

            if form.has_changed():

                updated_task = form.save(commit=False)

                # COMPLETED TIMESTAMP
                if updated_task.status == Task.Status.COMPLETED:

                    if old_status != Task.Status.COMPLETED:
                        updated_task.completed_at = timezone.now()

                else:
                    updated_task.completed_at = None

                # UPDATED TIMESTAMP
                updated_task.updated_at = timezone.now()

                updated_task.save()

                # SAVE SELECTED MANY-TO-MANY ASSIGNEES
                form.save_m2m()

                # ADD NEW ASSIGNEE
                add_new_assignee(form, updated_task)

                messages.success(
                    request,
                    'Task updated successfully!'
                )

            else:

                messages.info(
                    request,
                    'No changes were made!'
                )

            return redirect('tasks:task_list')

    else:
        form = TaskForm(instance=task)

    return render(
        request,
        'tasks/task_form.html',
        {
            'form': form,
            'page_title': 'Update Task',
            'task': task,
        }
    )


# TASK DETAIL
def task_detail(request, pk):

    task = get_object_or_404(Task, pk=pk)

    return render(
        request,
        'tasks/task_detail.html',
        {
            'task': task
        }
    )


# DELETE TASK
@require_POST
def task_delete(request, pk):

    task = get_object_or_404(Task, pk=pk)

    task.delete()

    messages.success(
        request,
        "Task deleted successfully!"
    )

    return redirect('tasks:task_list')


# BULK DELETE
@require_POST
def task_bulk_delete(request):

    selected_ids = request.POST.getlist('task_ids')

    if not selected_ids:
        messages.warning(
            request,
            'Please select at least one task!'
        )

        return redirect('tasks:task_list')

    valid_ids = [
        int(task_id)
        for task_id in selected_ids
        if task_id.isdigit()
    ]

    deleted_count, _ = Task.objects.filter(
        pk__in=valid_ids
    ).delete()

    if deleted_count:
        messages.success(
            request,
            f'{deleted_count} task(s) deleted successfully!'
        )
    else:
        messages.warning(
            request,
            'No matching tasks were found!'
        )

    return redirect('tasks:task_list')
