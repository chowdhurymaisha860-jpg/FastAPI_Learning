
# Student Management API

A RESTful API built with Python and FastAPI to manage student information. This project was developed as part of my 15-day Python API learning journey.

## Project Overview

The Student Management API allows users to create, retrieve, update, delete, and search student records.

## Features

- Create student records
- Retrieve all students
- Update student information
- Delete student records
- Search students by department
- Validate input using Pydantic
- Handle errors using HTTP status codes
- Interactive API documentation with Swagger UI

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Pydantic
- Git and GitHub
- Render
- python-dotenv

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /students/ | Retrieve all students |
| POST | /students/ | Create a student |
| PUT | /students/{student_name} | Update a student |
| DELETE | /students/{student_name} | Delete a student |
| GET | /students/search | Search by department |

## Project Structure

```text
FastAPI_Learning/
├── main.py
├── students.py
├── models.py
├── config.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/chowdhurymaisha860-jpg/FastAPI_Learning.git
```

2. Open the project folder:

```bash
cd FastAPI_Learning
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Start the API:

```bash
uvicorn main:app --reload
```

7. Open the documentation:

```text
http://127.0.0.1:8000/docs
```

## Live Demo
## Live Demo

Live API: [https://fastapi-learning-dlmj.onrender.com](https://fastapi-learning-dlmj.onrender.com)

Swagger Documentation:[https://fastapi-learning-dlmj.onrender.com/docs](https://fastapi-learning-dlmj.onrender.com/docs)

Alternative API Documentation: [https://fastapi-learning-dlmj.onrender.com/redoc](https://fastapi-learning-dlmj.onrender.com/redoc)

## Data Storage

This learning project currently uses an in-memory list to store student records. Data may be lost when the application restarts.

## Learning Outcomes

Through this project, I practised REST API development, request validation, error handling, project structure, Git version control, GitHub collaboration, and API deployment.
