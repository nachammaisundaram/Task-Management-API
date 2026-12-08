# Task Management API

A RESTful Task Management API built using **FastAPI, SQLite, and SQLAlchemy**. This project supports creating, retrieving, updating, and deleting tasks through API endpoints.

## Technologies Used

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Uvicorn

## Features

- Create a new task
- Retrieve all tasks
- Retrieve a task using its ID
- Update task details
- Delete a task
- Store task data persistently using SQLite
- Validate request data using Pydantic

## Project Structure

```text
Task-Management-API/
│
├── main.py
├── database.py
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd Task-Management-API
```

3. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Start the FastAPI server:

```bash
uvicorn main:app --reload
```

6. Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tasks` | Create a task |
| GET | `/tasks` | Retrieve all tasks |
| GET | `/tasks/{task_id}` | Retrieve a task by ID |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Database

SQLite is used to store task records persistently. SQLAlchemy ORM handles database operations, while Pydantic validates incoming request data.

## Learning Outcome

Practiced building REST APIs with FastAPI, implementing CRUD operations, integrating SQLite databases, and managing database sessions using SQLAlchemy.