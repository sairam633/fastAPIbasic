# Manual Setup Only

This file lists things you must do on your machine. Codex cannot know your MySQL password or install/configure machine-level services without your involvement.

## 1. Install Python

Where: your operating system.

Command:

```powershell
python --version
```

Expected: Python 3.11+.

If it fails: install Python from python.org and enable "Add Python to PATH" on Windows.

## 2. Install Node.js

Where: your operating system.

Command:

```powershell
node --version
npm --version
```

Expected: Node 18+ and npm.

If it fails: install Node.js LTS.

## 3. Install And Start MySQL Server

Where: your operating system or MySQL Installer.

Expected: MySQL service is running. MySQL Workbench is optional.

If it fails: start the MySQL service from Windows Services or your OS service manager.

## 4. Create Database

Where: MySQL Workbench or MySQL shell.

Command:

```sql
CREATE DATABASE employee_management;
```

Expected: database created.

If it fails: check your MySQL login permissions.

## 5. Create Backend Environment File

Where: project root.

Command:

```powershell
Copy-Item backend\.env.example backend\.env
```

Expected: `backend/.env` exists.

If it fails: create the file manually by copying the example content.

## 6. Edit Database URL

Where: `backend/.env`.

Command: no command; edit this line:

```env
DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/employee_management
```

Expected: username, password, host, port, and database match your local MySQL.

If it fails: verify password, database name, and MySQL service status.

## 7. Generate SECRET_KEY

Where: terminal.

Command:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Expected: a long random string.

If it fails: verify Python is installed.

## 8. Create Virtual Environment

Where: `backend/`.

Command:

```powershell
cd backend
python -m venv venv
venv\Scripts\activate
```

Expected: terminal prompt shows the virtual environment.

If it fails: check Python installation and permissions.

## 9. Install Backend Dependencies

Where: `backend/` with virtual environment active.

Command:

```powershell
pip install -r requirements.txt
```

Expected: packages install successfully.

If it fails: upgrade pip with `python -m pip install --upgrade pip`.

## 10. Run Migrations

Where: `backend/`.

Command:

```powershell
alembic upgrade head
```

Expected: MySQL tables are created.

If it fails: check `DATABASE_URL`, database existence, and MySQL server status.

## 11. Create First Admin

Where: `backend/`.

Command:

```powershell
python -m app.scripts.create_admin
```

Expected: prompt asks for email and password, then creates admin.

If it fails: run migrations first and verify the database connection.

## 12. Create Frontend Environment File

Where: project root.

Command:

```powershell
Copy-Item frontend\.env.example frontend\.env
```

Expected: `frontend/.env` exists.

If it fails: create it manually.

## 13. Install Frontend Packages

Where: `frontend/`.

Command:

```powershell
cd frontend
npm install
```

Expected: `node_modules/` is created.

If it fails: check Node/npm installation and internet connection.

## 14. Start Backend

Where: `backend/`.

Command:

```powershell
uvicorn app.main:app --reload
```

Expected: API runs at `http://localhost:8000`.

If it fails: check Python environment, imports, and MySQL connection.

## 15. Start Frontend

Where: `frontend/`.

Command:

```powershell
npm run dev
```

Expected: frontend runs at `http://localhost:5173`.

If it fails: run `npm install` first.

## 16. Login

Where: browser.

Open:

```text
http://localhost:5173
```

Expected: login with the admin created in step 11.

If it fails: check backend is running, CORS settings, and browser Network tab.

## 17. Open Swagger

Where: browser.

Open:

```text
http://localhost:8000/docs
```

Expected: interactive FastAPI API documentation.

If it fails: backend is not running or failed during startup.

