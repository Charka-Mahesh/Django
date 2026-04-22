# Student Task Manager — Django CRUD Application

A full-stack web application built with **Django** and **SQLite** for creating, reading, updating, and deleting tasks with priority and status tracking.

---

## Project Structure

```
taskmanager_project/
│
├── manage.py                        ← Django entry point
├── requirements.txt
├── README.md
│
├── taskmanager/                     ← Django project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── tasks/                           ← Main app (CRUD logic)
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py                    ← Task model
    ├── views.py                     ← Create, Read, Update, Delete
    ├── forms.py                     ← ModelForm with validation
    ├── urls.py                      ← URL routing
    └── templates/tasks/
        ├── base.html
        ├── task_list.html
        ├── task_detail.html
        ├── task_form.html
        └── task_confirm_delete.html
```

---

## Setup & Run

```bash
# 1. Clone the repo
git clone https://github.com/Charka-Mahesh/student-task-manager.git
cd student-task-manager

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# 3. Install Django
pip install -r requirements.txt

# 4. Run migrations
python manage.py makemigrations
python manage.py migrate

# 5. Start server
python manage.py runserver

# 6. Open browser → http://127.0.0.1:8000/
```

---

## Features

- Full CRUD — Create, Read, Update, Delete tasks
- Priority levels: High, Medium, Low
- Status tracking: Pending, In Progress, Completed
- Filter tasks by status and priority
- Live dashboard stats (total, pending, in progress, completed)
- Django Admin panel at `/admin/`

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.10+, Django 4.2 |
| Database | SQLite (via Django ORM) |
| Frontend | HTML5, CSS3, Django Templates |

---

## CS Concepts Demonstrated

- **OOP** — Model class inheriting from `django.db.models.Model`
- **DBMS** — Relational schema, CRUD operations, ORM queries
- **MVC/MVT** — Models, Views, Templates architecture
- **URL Routing** — RESTful URL patterns
- **Form Validation** — Django ModelForm

---

## Author

**Charka Mahesh** — B.Tech CSE (Data Science), 2024  
[GitHub](https://github.com/Charka-Mahesh) | [LinkedIn](https://linkedin.com/in/mahesh-charka)
