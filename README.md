# ToDo_Task_Management_System
## Django Task Management System (To-Do List)

### Features

- User Authentication – Registration, Login and Logout.
- Create, Read, Update and Delete (CRUD) Tasks.
- Task Status Management – ToDo, In Progress and Done.
- Task Priority – High, Medium and Low.
- Category Management.
- Task Search and Filtering.
- Pagination.
- Dashboard with Task Statistics.
- Multiple User Assignment.
- Due Date and Task Completion Tracking.

### Django ORM Relationships

Implemented the following database relationships:

**1. One-to-One Relationship**
- Created a one-to-one relationship between User and Contact/Profile.
- Each user has one contact/profile record.
- Each contact/profile belongs to one user.

**2. One-to-Many Relationship (Many-to-One)**
- Created a relationship between Category and Task.
- One category can contain multiple tasks.
- Each task belongs to one category.
- Implemented using `ForeignKey`.

**3. Many-to-Many Relationship**
- Created a relationship between Task and User (Assignee).
- One task can be assigned to multiple users.
- One user can be assigned multiple tasks.
- Implemented using `ManyToManyField`.

### Technologies Used

- Python
- Django
- SQLite3
- HTML5
- CSS3
- Bootstrap 5
- JavaScript

### Project Learning Outcomes

- Django Models and ORM.
- One-to-One, One-to-Many and Many-to-Many relationships.
- Authentication and Authorization.
- Django Forms and ModelForms.
- QuerySets and Field Lookups.
- `select_related()` and `prefetch_related()`.
- `aggregate()`, `annotate()` and `F()` expressions.
- Database Migrations.
- CRUD Operations.
