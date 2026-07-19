# Employee & Project Management System

A complete learning project for moving from MERN (`Node.js + Express.js + MongoDB`) to `Python + FastAPI + MySQL`.

The app includes JWT authentication, refresh-token cookies, role-based authorization, employees, projects, tasks, dashboard analytics, Axios interceptors, protected React routes, SQLAlchemy ORM, Alembic migrations, and pytest examples.

## Features

- FastAPI REST API with `/docs` and `/redoc`
- MySQL database through SQLAlchemy 2.x
- Alembic migrations
- Pydantic v2 validation
- Password hashing with bcrypt
- Access tokens plus persisted/revocable refresh tokens
- HttpOnly refresh-token cookie for local development
- Admin, manager, and employee roles
- CRUD for employees, projects, and tasks
- Pagination, filtering, sorting, and search
- Request logging middleware, CORS, and centralized errors
- React + Vite + Tailwind dashboard
- Axios API modules and interceptors
- Protected routes and role routes
- Backend tests

## Tech Stack

Backend: Python, FastAPI, Uvicorn, SQLAlchemy 2.x, PyMySQL, Alembic, Pydantic v2, python-jose, passlib/bcrypt, pytest, httpx.

Frontend: React, Vite, Tailwind CSS, React Router, Axios, Context API, Lucide React.

Not used: Docker, MongoDB, PostgreSQL, Redux, React Query, Next.js.

## Architecture

Request flow:

React Component
↓
Axios API function
↓
FastAPI router
↓
Dependency injection
↓
Pydantic schema validation
↓
Service
↓
Repository
↓
SQLAlchemy model
↓
MySQL

## Backend Execution Tree

Backend startup:

```text
uvicorn app.main:app --reload
|
+-- app/main.py
|   |
|   +-- configure_logging()
|   +-- app = FastAPI(...)
|   +-- app.add_middleware(RequestLoggingMiddleware)
|   +-- app.add_middleware(CORSMiddleware)
|   +-- register_exception_handlers(app)
|   +-- app.include_router(api_router, prefix="/api/v1")
|
+-- app/api/v1/api.py
|   |
|   +-- includes auth router
|   +-- includes users router
|   +-- includes employees router
|   +-- includes projects router
|   +-- includes tasks router
|   +-- includes dashboard router
```

Protected request execution:

```text
Browser / React
|
+-- Axios request with withCredentials=true
|   |
|   +-- sends HttpOnly access_token cookie automatically
|   +-- also sends Authorization header when an in-memory token exists
|
+-- FastAPI route, for example GET /api/v1/employees
|   |
|   +-- RequestLoggingMiddleware starts timer
|   +-- CORS middleware validates origin
|   +-- Depends(get_current_user)
|   |   |
|   |   +-- reads Authorization header first, or access_token cookie
|   |   +-- decodes JWT
|   |   +-- loads User through UserRepository
|   |
|   +-- Depends(get_db)
|   |   |
|   |   +-- opens SQLAlchemy Session
|   |
|   +-- Pydantic validates query/body data
|   +-- endpoint calls Service
|   +-- Service applies business rules
|   +-- Repository builds SQLAlchemy query
|   +-- SQLAlchemy executes SQL against MySQL
|   +-- Service commits/refreshes if needed
|   +-- FastAPI serializes response_model
|   +-- get_db closes Session
|   +-- RequestLoggingMiddleware logs status and duration
|
+-- Axios receives response
+-- React updates UI state
```

This maps well to Express:

- `express.Router()` -> `APIRouter`
- controller -> route function plus service
- Mongoose model -> SQLAlchemy model
- Joi/Zod -> Pydantic
- auth middleware -> `Depends(get_current_user)`
- `next(error)` -> `raise HTTPException` or custom exception handler

## Folder Structure

```text
backend/
  app/
    api/v1/endpoints/
    core/
    db/
    models/
    schemas/
    repositories/
    services/
    dependencies/
    middleware/
    scripts/
  alembic/
  tests/
frontend/
  src/
    api/
    components/
    context/
    pages/
    routes/
README.md
MANUAL_SETUP.md
```

## Setup From Zero

Install Python, Node.js, and local MySQL Server first. Then create the database manually:

```sql
CREATE DATABASE employee_management;
```

Copy environment files:

```powershell
Copy-Item backend\.env.example backend\.env
Copy-Item frontend\.env.example frontend\.env
```

Edit `backend/.env` with your MySQL username/password.

Generate a strong secret:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Put that value in `SECRET_KEY`.

## Backend

```powershell
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
python -m app.scripts.create_admin
uvicorn app.main:app --reload
```

macOS/Linux activation:

```bash
source venv/bin/activate
```

`uvicorn app.main:app --reload` means:

- `uvicorn`: ASGI server
- `app.main`: Python module `backend/app/main.py`
- `app`: FastAPI instance inside that module
- `--reload`: restart when code changes

Backend URL: `http://localhost:8000`

Swagger: `http://localhost:8000/docs`

ReDoc: `http://localhost:8000/redoc`

## Frontend

```powershell
cd frontend
npm install
npm run dev
```

Frontend URL: `http://localhost:5173`

## MySQL And Alembic

Alembic is the migration tool. It records database schema changes as versioned Python files.

Useful commands:

```powershell
alembic revision --autogenerate -m "describe change"
alembic upgrade head
alembic downgrade -1
```

`Base.metadata.create_all()` can create tables directly, but production apps normally use migrations because migrations are reviewable, repeatable, and versioned. This project includes `backend/alembic/versions/20260719_0001_initial.py`.

## Roles

Public registration creates only `employee` users. A browser client must never self-register as admin. Create the first admin with:

```powershell
cd backend
python -m app.scripts.create_admin
```

Admins manage users, employees, projects, tasks, and dashboard data. Managers can manage projects/tasks and employees. Employees can view protected data and update permitted task status.

## Troubleshooting

CORS: this app uses credentials for refresh cookies, so FastAPI cannot use `allow_origins=["*"]`. `FRONTEND_URL` must match the browser origin exactly, usually `http://localhost:5173`.

MySQL connection: check database name, username, password, server status, and port in `DATABASE_URL`.

Migrations: run from `backend/`, activate the virtual environment, and verify `backend/.env` exists.

JWT: if every protected request returns 401, log in again, check the browser Network tab for `Authorization: Bearer ...`, and confirm the refresh cookie exists under `/api/v1/auth`.

422 validation errors: FastAPI is telling you request body or query parameters do not match the Pydantic schema. Open `/docs` to inspect the expected shape.

## Screenshots

Add screenshots here after running locally:

- Login
- Dashboard
- Employees
- Projects
- Tasks
- Swagger UI

## Future Improvements

- Add project member management UI
- Add password reset flow
- Add audit logs
- Add CSV export
- Add stricter employee-only data scoping
- Add MySQL-backed integration test database for CI

Read [backend/README.md](backend/README.md) for the detailed FastAPI learning guide and the Axios walkthrough.
