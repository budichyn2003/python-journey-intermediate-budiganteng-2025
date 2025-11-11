# Flask To-Do Web App

A simple but functional To-Do application built with Flask, featuring CRUD operations and SQLite database.

## Features

- Create, Read, Update, and Delete tasks
- SQLite database for data persistence
- Jinja2 templates for dynamic HTML rendering
- Basic styling with CSS

## Project Structure

```
01-flask-todo/
│
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   └── database.db
│
├── static/
│   └── style.css
│
├── templates/
│   ├── base.html
│   ├── index.html
│   └── edit.html
│
├── .env
├── .gitignore
├── requirements.txt
└── run.py
```

## Setup Instructions

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
# Create .env file with:
FLASK_APP=run.py
FLASK_ENV=development
SECRET_KEY=your-secret-key
```

5. Initialize the database:
```bash
flask shell
>>> from app.models import db
>>> db.create_all()
>>> exit()
```

6. Run the application:
```bash
flask run
```

Visit `http://127.0.0.1:5000` in your browser to use the application.

## Learning Objectives

- Flask application structure
- Database operations with SQLAlchemy
- Template inheritance with Jinja2
- Form handling and validation
- Basic CRUD operations
- URL routing in Flask
- Static file management

## Next Steps

- Add user authentication
- Implement task categories
- Add due dates for tasks
- Improve UI/UX
- Add task priority levels