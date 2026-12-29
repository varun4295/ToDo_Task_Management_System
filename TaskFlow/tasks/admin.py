
from django.contrib import admin
from .models import Task, Category, Person


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
    )

    search_fields = (
        'name',
    )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
    )


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'title',
        'display_assignees',
        'category',
        'status',
        'priority',
        'due_date',
        'created_at',
        'updated_at',
        'completed_at',
    )

    list_filter = (
        'status',
        'priority',
        'category',
    )

    search_fields = (
        'title',
        'assignees__name',
        'category__name',
    )

    @admin.display(description='Assignees')
    def display_assignees(self, obj):

        return ', '.join(
            person.name for person in obj.assignees.all()
        )
