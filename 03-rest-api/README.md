# FastAPI REST API Project

A modern REST API built with FastAPI, featuring authentication, documentation, and database integration.

## Features

- CRUD operations for products/books/movies
- Automatic API documentation with Swagger UI
- Authentication and authorization
- Database integration with SQLAlchemy
- Request/Response validation with Pydantic
- Proper error handling
- Database migrations with Alembic

## Project Structure

```
03-rest-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── models.py
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── schemas.py
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   └── endpoints.py
│   │
│   └── core/
│       ├── config.py
│       └── security.py
│
├── alembic/
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
│
├── tests/
│   ├── __init__.py
│   ├── test_api.py
│   └── test_models.py
│
├── .env
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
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
DATABASE_URL=sqlite:///./api.db
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

5. Initialize database and run migrations:
```bash
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

6. Run the application:
```bash
uvicorn app.main:app --reload
```

Visit `http://127.0.0.1:8000/docs` for interactive API documentation.

## API Endpoints

### Authentication
- POST /api/auth/register - Register new user
- POST /api/auth/login - Login user

### Items
- GET /api/items - List all items
- POST /api/items - Create new item
- GET /api/items/{id} - Get specific item
- PUT /api/items/{id} - Update item
- DELETE /api/items/{id} - Delete item

## Testing

Run tests with pytest:
```bash
pytest
```

## Learning Objectives

- Modern API development with FastAPI
- Authentication and JWT tokens
- Request/Response validation
- Database integration and migrations
- API documentation with OpenAPI/Swagger
- Testing REST APIs
- Error handling and status codes

## Next Steps

- Add rate limiting
- Implement caching
- Add file upload functionality
- Create admin endpoints
- Add filtering and pagination
- Implement logging system
- Add more test coverage