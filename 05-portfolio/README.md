# Portfolio Website

A professional portfolio website built with Flask, featuring both static and dynamic content.

## Features

- Responsive design
- Project showcase
- Skills section
- Contact form
- Blog section
- Admin panel for content management
- SEO optimized

## Project Structure

```
05-portfolio/
│
├── app/
│   ├── __init__.py
│   ├── routes.py
│   └── utils.py
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   └── responsive.css
│   │
│   ├── js/
│   │   └── main.js
│   │
│   ├── img/
│   └── projects/
│
├── templates/
│   ├── layouts/
│   │   └── base.html
│   │
│   ├── components/
│   │   ├── header.html
│   │   ├── footer.html
│   │   └── contact.html
│   │
│   ├── pages/
│   │   ├── home.html
│   │   ├── about.html
│   │   ├── projects.html
│   │   ├── blog.html
│   │   └── contact.html
│   │
│   └── error/
│       ├── 404.html
│       └── 500.html
│
├── content/
│   ├── projects.json
│   └── blog/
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
SECRET_KEY=your-secret-key
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

5. Run the application:
```bash
flask run
```

Visit `http://127.0.0.1:5000` in your browser.

## Project Sections

### Home
- Hero section
- Featured projects
- Skills overview
- Quick contact

### About
- Professional summary
- Education
- Experience
- Skills detail

### Projects
- Project grid/list
- Project details
- Technologies used
- Live demos

### Blog
- Article list
- Article detail
- Categories
- Search

### Contact
- Contact form
- Social media links
- Location map

## Learning Objectives

- Flask routing and views
- Template inheritance
- Static file management
- Form handling
- Email integration
- Error handling
- SEO optimization
- Responsive design
- JSON data management

## Next Steps

- Add a CMS for content management
- Implement blog comments
- Add project filtering
- Create an admin interface
- Add animations
- Implement dark mode
- Add multi-language support
- Optimize performance
- Add analytics integration