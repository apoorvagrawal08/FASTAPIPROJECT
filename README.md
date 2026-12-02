# FastAPI Project

A backend project built using FastAPI and Python, featuring CRUD operations, JWT authentication, SQLAlchemy ORM, and pagination.

## Tech Stack
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT Authentication

## Features
- Create, read, update, and delete blogs
- User authentication using JWT
- Password hashing
- Database integration using SQLAlchemy
- Pagination
- Search functionality

## Project Structure

```text
FASTAPIPROJECT/
├── main.py
├── auth.py
├── database.py
├── models.py
├── schemas.py
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/apoorvagrawal08/FASTAPIPROJECT.git
```

2. Enter the project folder:

```bash
cd FASTAPIPROJECT
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate it on Windows:

```bash
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install fastapi uvicorn sqlalchemy python-jose passlib python-multipart
```

6. Run the application:

```bash
uvicorn main:app --reload
```

## API Documentation

Open:

http://127.0.0.1:8000/docs

