# Blog Platform

A Flask-based blog platform with user authentication, image upload, and rich text editing capabilities.

## Features

- User registration and authentication
- Create, edit, and delete blog posts
- Image upload functionality
- Rich text editing
- Comment system
- User profiles

## Project Structure

```
02-blog-platform/
│
├── app/
│   ├── __init__.py
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── forms.py
│   │   └── routes.py
│   │
│   ├── blog/
│   │   ├── __init__.py
│   │   ├── forms.py
│   │   └── routes.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── post.py
│   │
│   └── uploads/
│
├── static/
│   ├── css/
│   ├── js/
│   └── uploads/
│
├── templates/
│   ├── auth/
│   │   ├── login.html
│   │   ├── register.html
│   │   └── profile.html
│   │
│   ├── blog/
│   │   ├── create.html
│   │   ├── edit.html
│   │   ├── list.html
│   │   └── view.html
│   │
│   └── base.html
│
├── .env
├── .gitignore
├── config.py
├── requirements.txt
└── run.py
```

## Setup Instructions

1. Create virtual environment:
```bash
python -m venv venv
py -3.10 -m venv venv
```

2. Activate virtual environment:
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
SECRET_KEY=myflasksecret2025
DATABASE_URL=sqlite:///blog.db
UPLOAD_FOLDER=static/uploads
```

5. Initialize database:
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

Visit `http://127.0.0.1:5000` in your browser.

## Learning Objectives

- User authentication and authorization
- File upload handling
- Database relationships
- Form handling and validation
- Blueprint organization in Flask
- Session management
- Static file handling

## Next Steps

- Add categories and tags
- Implement search functionality
- Add social sharing
- Create an admin panel
- Add user roles and permissions
- Implement a newsletter system