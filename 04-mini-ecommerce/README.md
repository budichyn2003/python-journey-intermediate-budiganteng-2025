# Mini E-Commerce Platform

A Flask-based e-commerce platform with essential features for online shopping.

## Features

- User authentication and profiles
- Product catalog with categories
- Shopping cart functionality
- Order management
- Basic payment integration
- Admin dashboard
- Product search and filtering

## Project Structure

```
04-mini-ecommerce/
│
├── app/
│   ├── __init__.py
│   │
│   ├── admin/
│   │   ├── __init__.py
│   │   ├── forms.py
│   │   └── routes.py
│   │
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── forms.py
│   │   └── routes.py
│   │
│   ├── cart/
│   │   ├── __init__.py
│   │   └── routes.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── product.py
│   │   └── order.py
│   │
│   └── products/
│       ├── __init__.py
│       ├── forms.py
│       └── routes.py
│
├── static/
│   ├── css/
│   ├── js/
│   └── uploads/
│
├── templates/
│   ├── admin/
│   │   ├── dashboard.html
│   │   ├── products.html
│   │   └── orders.html
│   │
│   ├── auth/
│   │   ├── login.html
│   │   └── register.html
│   │
│   ├── cart/
│   │   ├── view.html
│   │   └── checkout.html
│   │
│   ├── products/
│   │   ├── list.html
│   │   └── detail.html
│   │
│   └── base.html
│
├── migrations/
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
DATABASE_URL=sqlite:///shop.db
STRIPE_PUBLIC_KEY=your-stripe-public-key
STRIPE_SECRET_KEY=your-stripe-secret-key
```

5. Initialize database and migrations:
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

6. Run the application:
```bash
flask run
```

Visit `http://127.0.0.1:5000` in your browser.

## Learning Objectives

- Complex database relationships
- Shopping cart implementation
- Payment gateway integration
- Admin panel development
- Session management
- Form handling and validation
- File upload and management
- User roles and permissions

## Next Steps

- Add product reviews and ratings
- Implement wishlist functionality
- Add product variants
- Improve search with filters
- Add order tracking
- Implement email notifications
- Add product recommendations
- Improve admin dashboard
- Add inventory management