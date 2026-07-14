# Task Manager — Zahraa Ahmed

A full-stack task management web app built with **Django**. Users can sign up, log in, and manage their own personal to-do list: create, edit, complete, filter, and delete tasks by priority and due date.

Built as a portfolio project to demonstrate full-stack development skills (backend, database, authentication, and templated frontend).

## Features

- User authentication (sign up / log in / log out)
- Each user only sees their own tasks
- Create, edit, delete tasks
- Mark tasks complete / active
- Filter by All / Active / Completed
- Priority levels (Low / Medium / High) and optional due date
- Clean, responsive, dark UI matching the developer's portfolio branding

## Tech stack

- Python / Django
- SQLite (default local database)
- Django templates + vanilla CSS (no frontend framework)

## Running it locally

1. Clone the repository and move into it:
   ```bash
   git clone https://github.com/YOUR_USERNAME/task-manager.git
   cd task-manager
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS / Linux:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Apply database migrations:
   ```bash
   python manage.py migrate
   ```

5. (Optional) Create an admin account:
   ```bash
   python manage.py createsuperuser
   ```

6. Run the development server:
   ```bash
   python manage.py runserver
   ```

7. Open your browser at `http://127.0.0.1:8000/` — sign up for an account and start adding tasks.

## Project structure

```
taskmanager/
├── manage.py
├── requirements.txt
├── taskmanager/        # project settings, URLs
├── tasks/               # the app: models, views, forms, templates
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── templates/
├── templates/base.html
└── static/css/style.css
```

## Notes

This project runs locally with SQLite by default. For a live public demo, it would need to be deployed to a host that supports Python/Django (e.g. Render, Railway, or PythonAnywhere), since GitHub Pages only serves static files (HTML/CSS/JS) and cannot run a Django backend.
