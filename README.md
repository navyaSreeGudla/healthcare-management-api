# Healthcare Management API

A RESTful backend API built using Django REST Framework and PostgreSQL to manage patients, doctors, and their assignments.

## Tech Stack

- Python
- Django
- Django REST Framework
- PostgreSQL
- JWT Authentication (Simple JWT)

## Features

- User registration and login
- JWT authentication and token refresh
- Patient CRUD operations
- Doctor CRUD operations
- Assign doctors to patients
- View patient-doctor mappings
- Delete mappings
- User-specific patient access and authorization
- Input validation and error handling

## Project Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd health_care
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named `healthcare_db`.

Create a `.env` file in the project root:

```env
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432
```

Use your own PostgreSQL credentials. Never commit your `.env` file.

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/` | Register a user |
| POST | `/api/auth/login/` | Obtain JWT tokens |
| POST | `/api/auth/token/refresh/` | Refresh access token |
| GET, POST | `/api/patients/` | List and create patients |
| GET, PUT, PATCH, DELETE | `/api/patients/<id>/` | Retrieve, update, delete patient |
| GET, POST | `/api/doctors/` | List and create doctors |
| GET, PUT, PATCH, DELETE | `/api/doctors/<id>/` | Retrieve, update, delete doctor |
| GET, POST | `/api/mappings/` | List and create mappings |
| DELETE | `/api/mappings/<id>/` | Delete a mapping |
| GET | `/api/mappings/patient/<patient_id>/` | View a patient's doctors |

## Authentication

Protected endpoints require a JWT access token in the Authorization header:

```http
Authorization: Bearer <access_token>
```

Obtain tokens using the login endpoint.

## Running Tests

Run all automated tests:

```bash
python manage.py test
```

The project includes tests for patient, doctor, and patient-doctor mapping APIs, including validation and authentication.

## Security

- Passwords are stored using Django's password hashing.
- JWT authentication protects API endpoints.
- Patients can only access their own patient records.
- Environment variables are used for database credentials.
