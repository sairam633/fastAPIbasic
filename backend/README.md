# FastAPI Learning Guide For Express Developers

This backend teaches how to move from Express/Mongoose to FastAPI/SQLAlchemy/MySQL while keeping familiar ideas: routers, schemas, services, repositories, middleware, JWT, and clean REST endpoints.

## Python Backend Basics

A Python file is a module. A folder with `__init__.py` is a package. Imports such as `from app.services.auth_service import AuthService` work because `app` is a package.

Type hints make code easier to read and help FastAPI/Pydantic produce accurate docs:

```python
def get_employee(employee_id: int) -> Employee:
    ...
```

A virtual environment keeps project packages separate from global Python packages:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## FastAPI Basics

`app/main.py` creates the app:

```python
app = FastAPI(title=settings.app_name)
app.include_router(api_router, prefix="/api/v1")
```

Routes use decorators:

```python
@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    return EmployeeService(db).get(employee_id)
```

FastAPI automatically reads:

- path params from `{employee_id}`
- query params from function parameters
- JSON bodies from Pydantic models
- dependencies from `Depends(...)`

## Express vs FastAPI

| Express.js | FastAPI |
| --- | --- |
| `app = express()` | `app = FastAPI()` |
| `express.Router()` | `APIRouter()` |
| `app.use()` | middleware and dependencies |
| `req.params.id` | `employee_id: int` |
| `req.query.page` | `page: int = Query(1)` |
| `req.body` | `payload: EmployeeCreate` |
| `res.json(data)` | `return data` |
| `res.status(201).json(data)` | `@router.post(..., status_code=201)` |
| `next(error)` | `raise HTTPException` or custom exception |
| Mongoose model | SQLAlchemy model |
| Joi/Zod validation | Pydantic validation |
| JWT middleware | `Depends(get_current_user)` |

## Request Lifecycle

React
↓
Axios
↓
FastAPI router
↓
Dependency
↓
Pydantic validation
↓
Service
↓
Repository
↓
SQLAlchemy
↓
MySQL
↓
Response
↓
Axios
↓
React UI

Example: `Employees.jsx` calls `employeeApi.getEmployees()`. That calls `api.get("/employees")`. Axios attaches the access token. FastAPI runs `get_current_user`, validates query params, then the endpoint calls `EmployeeService`, which calls `EmployeeRepository`, which builds a SQLAlchemy `select(Employee)` query.

## Backend Execution Tree

Application startup begins here:

```text
Command:
uvicorn app.main:app --reload

Execution:
app/main.py
|
+-- imports settings from app/core/config.py
+-- imports api_router from app/api/v1/api.py
+-- imports exception handlers from app/core/exceptions.py
+-- imports logging setup from app/core/logging_config.py
+-- imports RequestLoggingMiddleware
+-- configure_logging()
+-- app = FastAPI(...)
+-- app.add_middleware(RequestLoggingMiddleware)
+-- app.add_middleware(CORSMiddleware)
+-- register_exception_handlers(app)
+-- app.include_router(api_router, prefix="/api/v1")
+-- defines GET /health
```

Router registration:

```text
app/api/v1/api.py
|
+-- auth.router       -> /api/v1/auth
+-- users.router      -> /api/v1/users
+-- employees.router  -> /api/v1/employees
+-- projects.router   -> /api/v1/projects
+-- tasks.router      -> /api/v1/tasks
+-- dashboard.router  -> /api/v1/dashboard
```

Example request execution for `GET /api/v1/employees`:

```text
HTTP request reaches FastAPI
|
+-- RequestLoggingMiddleware
|   +-- starts timer and creates request id
|
+-- CORSMiddleware
|   +-- checks browser origin and credentials rules
|
+-- employees.py route function
|   |
|   +-- Depends(pagination_params)
|   |   +-- validates page and page_size
|   |
|   +-- Depends(get_current_user)
|   |   +-- reads Authorization header if present
|   |   +-- otherwise reads HttpOnly access_token cookie
|   |   +-- decodes JWT with app/core/security.py
|   |   +-- loads user with UserRepository
|   |
|   +-- Depends(get_db)
|   |   +-- creates SQLAlchemy Session from app/db/session.py
|   |
|   +-- EmployeeService.list(...)
|       |
|       +-- EmployeeRepository.build_list_query(...)
|       +-- app/utils/pagination.py paginate(...)
|       +-- SQLAlchemy select(Employee)
|       +-- MySQL returns rows
|
+-- FastAPI validates/serializes PaginatedResponse[EmployeeResponse]
+-- get_db closes the database Session
+-- RequestLoggingMiddleware logs method, path, status, duration
+-- JSON response returns to Axios
```

Mutation request execution, for example `POST /api/v1/employees`:

```text
FastAPI route
|
+-- role dependency checks admin/manager
+-- Pydantic validates EmployeeCreate body
+-- EmployeeService.create(...)
|   |
|   +-- checks duplicate email/code
|   +-- creates SQLAlchemy Employee model
|   +-- repository adds model to Session
|   +-- db.commit()
|   +-- db.refresh(employee)
|
+-- response_model removes unsafe/internal fields
```

## Pydantic

Pydantic schemas live in `app/schemas/`. They validate request bodies and shape responses.

`EmployeeCreate` is for incoming JSON. `EmployeeUpdate` allows partial fields. `EmployeeResponse` is safe output and does not expose internal fields.

SQLAlchemy models represent database tables. Pydantic schemas represent API contracts. In MERN, a Mongoose schema often handles persistence shape and validation together. In FastAPI, SQLAlchemy and Pydantic are intentionally separate.

## SQLAlchemy

SQLAlchemy models live in `app/models/`.

Important pieces:

- `Base`: declarative base that tracks mapped models
- `Mapped[...]`: type-aware mapped attribute
- `mapped_column(...)`: table column definition
- `ForeignKey`: relational link to another table
- `relationship`: Python object navigation between models
- `select(...)`: modern SQLAlchemy 2 query construction
- `Session`: unit of work for queries and transactions
- `commit()`: persist transaction
- `rollback()`: undo failed transaction
- `refresh()`: reload database-generated values
- `flush()`: send pending SQL without committing yet

In MongoDB/Mongoose you often use references and `populate()`. In SQL, relationships use foreign keys and joins. A one-to-one relationship exists between `User` and `Employee`. One-to-many exists between `Project` and `Task`. Many-to-many exists between `Project` and `Employee` through `project_members`.

## Alembic

Alembic is database migrations for SQLAlchemy. It is similar to keeping versioned schema changes instead of letting code silently mutate tables.

Commands:

```powershell
alembic revision --autogenerate -m "initial migration"
alembic upgrade head
```

`Base.metadata.create_all()` creates missing tables but does not provide a history of schema changes. Production apps use migrations because deployments need repeatable, reviewable database changes.

## Dependency Injection

FastAPI dependencies are declared with `Depends(...)`.

```python
def get_current_user(...):
    ...

@router.get("/me")
def me(current_user: User = Depends(get_current_user)):
    return current_user
```

Express equivalent:

```js
router.get("/me", verifyToken, controller)
```

FastAPI dependencies can return values, validate input, open/close resources, and compose with other dependencies. `get_db()` opens a SQLAlchemy session per request and closes it after the request.

Role authorization uses:

```python
Depends(require_roles(UserRole.ADMIN, UserRole.MANAGER))
```

## JWT And Refresh Tokens

Login flow:

1. User posts email/password to `/api/v1/auth/login`.
2. Backend finds user by email.
3. Password is verified against `password_hash`.
4. Backend returns a short-lived access token.
5. Backend sets a longer-lived refresh token as an HttpOnly cookie.
6. Frontend keeps the access token in memory.
7. Backend also stores the access token in an HttpOnly `access_token` cookie.
8. Axios sends cookies automatically because `withCredentials: true`.
9. Axios also sends `Authorization: Bearer <token>` while the in-memory token exists.
10. After page refresh, React memory is empty, but the HttpOnly cookie remains.
11. `/auth/me` can authenticate from the cookie and restore the user.
12. If access token expires, Axios calls `/auth/refresh`.
13. Backend validates the refresh cookie, revokes the old refresh token, stores a new hashed token identifier, sets fresh cookies, and returns a new access token.

The database stores only the refresh token identifier hash, not the raw refresh token. If the database leaks, attackers do not receive usable refresh tokens.

Passwords are never stored directly:

password
↓
bcrypt hash
↓
database

Login verifies:

login password
↓
bcrypt verify
↓
stored hash

JWT payloads must not contain secrets. They are signed, not encrypted.

## Middleware

`RequestLoggingMiddleware` logs method, path, status code, duration, and request id. It does not log passwords, tokens, or cookies.

Express:

```js
app.use(cors())
app.use(express.json())
app.use(requestLogger)
```

FastAPI:

```python
app.add_middleware(RequestLoggingMiddleware)
app.add_middleware(CORSMiddleware, ...)
```

## CORS

Frontend runs on `http://localhost:5173`. Backend runs on `http://localhost:8000`. These are different origins.

Because refresh tokens use cookies, CORS must enable credentials:

```python
allow_origins=[settings.frontend_url]
allow_credentials=True
```

Do not use wildcard origins with credentials. Browsers reject `Access-Control-Allow-Origin: *` when cookies are included.

## Errors

Custom exceptions live in `app/core/exceptions.py`.

Responses follow:

```json
{
  "success": false,
  "message": "Employee not found",
  "detail": null
}
```

Important status codes:

- `200`: success
- `201`: created
- `204`: deleted/no body
- `400`: bad request
- `401`: not authenticated
- `403`: authenticated but not allowed
- `404`: not found
- `409`: duplicate/conflict
- `422`: validation failed
- `500`: unexpected server error

Express uses `next(error)` and error middleware. FastAPI uses `HTTPException`, custom exceptions, and registered exception handlers.

## Swagger

Open `http://localhost:8000/docs`. FastAPI generates OpenAPI docs from route decorators, type hints, Pydantic schemas, and response models.

## Sync vs Async

This project uses synchronous SQLAlchemy with PyMySQL. That is intentional for clarity and compatibility with local MySQL.

`async def` does not magically make blocking database drivers non-blocking. If your database driver is synchronous, calling it inside `async def` still blocks. For this learning project, normal `def` endpoints plus synchronous SQLAlchemy are straightforward and production-acceptable for many apps.

## Testing

Tests use pytest and FastAPI `TestClient`.

```powershell
cd backend
pytest
```

The app itself uses MySQL. Tests use an explicit in-memory SQLite override to keep beginner setup simple and fast. That tradeoff is documented here because MySQL and SQLite are not identical. For production-grade CI, add a separate MySQL test database and run migrations against it.

# HOW AXIOS WORKS IN THIS REACT APPLICATION

React Component
↓
API function
↓
Axios instance
↓
Request interceptor
↓
HTTP Request
↓
FastAPI
↓
HTTP Response
↓
Response interceptor
↓
API function
↓
React Component

Actual files:

- `frontend/src/pages/employees/Employees.jsx`
- `frontend/src/api/employeeApi.js`
- `frontend/src/api/axiosInstance.js`

`Employees.jsx` calls:

```js
employeeApi.getEmployees(params)
```

`employeeApi.js` calls:

```js
api.get("/employees", { params: cleanParams(params) })
```

`axiosInstance.js` creates one configured client:

```js
const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
  withCredentials: true,
  headers: { "Content-Type": "application/json" }
});
```

`baseURL` means `api.get("/employees")` becomes `http://localhost:8000/api/v1/employees`.

GET with query params:

```js
api.get("/employees", { params: { page: 1, search: "sai" } })
```

POST with JSON body:

```js
api.post("/employees", payload)
```

PATCH:

```js
api.patch(`/employees/${id}`, payload)
```

DELETE:

```js
api.delete(`/employees/${id}`)
```

Request interceptor:

```js
api.interceptors.request.use((config) => {
  const token = getAccessToken();
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});
```

The project now supports two access-token paths:

- HttpOnly `access_token` cookie: survives page refresh and is not readable by JavaScript.
- In-memory token plus `Authorization` header: useful for the learning flow, Swagger-style manual testing, and immediate request retries.

The backend accepts the header first and falls back to the cookie in `app/dependencies/auth.py`.

Response interceptor:

1. API returns `401`.
2. Axios checks the request was not already retried.
3. Axios calls `/auth/refresh`.
4. Backend reads the HttpOnly refresh cookie.
5. Backend returns a new access token.
6. Axios retries the original failed request.
7. If refresh fails, auth state is cleared.

The code also queues simultaneous failed requests so five expired requests do not cause five independent refresh races.

Axios errors:

- `error.response`: server responded with a status like 401, 403, 422, or 500
- `error.request`: browser sent the request but got no response
- no `response` or `request`: request setup failed

Debug in browser DevTools Network tab:

- Request URL
- Request method
- Status code
- Request headers
- `Authorization`
- Payload
- Response
- Cookies

Common frontend/API failures:

- `ERR_NETWORK`: backend not running or CORS/network issue
- CORS error: `FRONTEND_URL` mismatch or credentials misconfiguration
- `401`: missing/expired/invalid token
- `403`: authenticated user has wrong role
- `404`: wrong URL or missing resource
- `422`: body/query shape does not match Pydantic schema
- `500`: backend bug or database problem

Loading state is normal React state:

```js
const [data, setData] = useState(null);
useEffect(() => {
  employeeApi.getEmployees(params).then(setData);
}, []);
```

Forms collect values in component state and send JSON through API modules. API calls are not scattered across the UI; components call domain modules like `employeeApi`, `projectApi`, and `taskApi`.

Frontend route protection is not security. It improves UX. Backend role checks with `Depends(require_roles(...))` are the real security boundary.

# FASTAPI FOR AN EXPRESS DEVELOPER — CHEAT SHEET

Express:

```js
router.get("/employees/:id", controller)
```

FastAPI:

```python
@router.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    ...
```

Express:

```js
const page = req.query.page
```

FastAPI:

```python
page: int = Query(1, ge=1)
```

Express:

```js
const payload = req.body
```

FastAPI:

```python
payload: EmployeeCreate
```

Express middleware:

```js
router.post("/admin", verifyToken, requireAdmin, controller)
```

FastAPI:

```python
@router.post("/admin")
def route(_: User = Depends(require_roles(UserRole.ADMIN))):
    ...
```

Express response:

```js
res.status(201).json(data)
```

FastAPI:

```python
@router.post("", status_code=status.HTTP_201_CREATED)
def create():
    return data
```

Express error:

```js
try {
  ...
} catch (err) {
  next(err)
}
```

FastAPI:

```python
raise NotFoundError("Employee not found")
```
