# FastAPI Book Management API

A RESTful Book Management API developed using **FastAPI**. The project provides book, author, and category management, relational database operations, and automated API testing.

PostgreSQL is used as the primary application database, while SQLite is used as an independent test database to ensure test isolation.

## Features

- **Book Management:** Create, list, retrieve, update, delete, and search books.
- **Author Management:** Create, list, retrieve, update, delete, and search authors.
- **Category Management:** Create, list, retrieve, update, and delete categories.
- **Database Relationships:** Relationships between books, authors, and categories.
- **Data Validation:** Request and response validation using Pydantic schemas.
- **Automated Testing:** API endpoint testing with Pytest.
- **Isolated Test Database:** SQLite is used for testing independently of the main application database.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Backend Development |
| FastAPI | REST API Development |
| PostgreSQL | Primary Application Database |
| SQLite | Test Database |
| SQLAlchemy | ORM and Database Operations |
| Pydantic | Data Validation and Schema Management |
| Pytest | Automated Testing |
| HTTPX | API Testing |

## Database Architecture

The project uses two separate databases for application operations and automated testing.

### PostgreSQL – Main Database

- Stores the application's primary data.
- Manages book, author, and category records.
- Database operations are handled through SQLAlchemy ORM.

### SQLite – Test Database

- Used exclusively for automated tests.
- Provides an isolated testing environment.
- Keeps test operations separate from the main PostgreSQL database.
- Prevents automated tests from affecting actual application data.

## Project Structure

```text
FastAPI-Book-Management/
│
├── main.py
├── database.py
├── model.py
├── schemas.py
│
├── tests/
│   ├── conftest.py
│   ├── test_book.py
│   ├── test_author.py
│   └── test_category.py
│
├── .env
├── .gitignore
└── requirements.txt
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/erkutelk/FastAPI-Book-Management-and-Testing.git
```

### 2. Navigate to the Project Directory

```bash
cd FastAPI-Book-Management-and-Testing
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the PostgreSQL Connection

Create a `.env` file in the project root directory and add your PostgreSQL connection string:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/fastapi_db
```

Replace the username, password, and database name with your own PostgreSQL credentials.

### 7. Run the Application

```bash
uvicorn main:app --reload
```

## API Documentation

Once the application is running, you can access the interactive API documentation through:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## Automated Testing

Automated API tests are implemented using Pytest.

Run the tests with:

```bash
pytest -v
```

SQLite is used as a separate test database to keep automated testing independent of the main PostgreSQL database.

## Project Objectives

This project was developed to gain practical experience in:

- Building RESTful APIs with FastAPI
- Database operations using SQLAlchemy ORM
- PostgreSQL database management
- Relational database design
- Data validation with Pydantic
- Automated API testing with Pytest
- Creating isolated test environments with SQLite

---

**Developer:** [Erkut Elik](https://github.com/erkutelk)