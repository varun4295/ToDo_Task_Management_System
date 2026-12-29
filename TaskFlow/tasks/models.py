
from django.db import models


# PERSON MODEL
class Person(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.name


class Category(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.name


class Task(models.Model):

    # STATUS OPTIONS
    class Status(models.TextChoices):
        TODO = 'todo', 'To Do'
        IN_PROGRESS = 'in_progress', 'In Progress'
        COMPLETED = 'completed', 'Completed'

    # PRIORITY OPTIONS
    class Priority(models.TextChoices):
        HIGH = 'high', 'High'
        MEDIUM = 'medium', 'Medium'
        LOW = 'low', 'Low'

    # TASK INFORMATION
    title = models.CharField(max_length=200)

    description = models.TextField(
        blank=True
    )



    # NEW MANY-TO-MANY RELATIONSHIP
    assignees = models.ManyToManyField(
        Person,
        blank=True,
        related_name='tasks'
    )

    # CATEGORY RELATIONSHIP
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    # TASK STATUS
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.TODO
    )

    # TASK PRIORITY
    priority = models.CharField(
        max_length=10,
        choices=Priority.choices,
        default=Priority.MEDIUM
    )

    # DEADLINE
    due_date = models.DateField(
        null=True,
        blank=True
    )

    # TIMESTAMP FIELDS
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
