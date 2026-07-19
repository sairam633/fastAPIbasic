def test_login(client):
    client.post("/api/v1/auth/register", json={"email": "user@example.com", "password": "Password123!"})
    response = client.post("/api/v1/auth/login", json={"email": "user@example.com", "password": "Password123!"})
    assert response.status_code == 200
    assert response.json()["access_token"]


def test_invalid_login(client):
    response = client.post("/api/v1/auth/login", json={"email": "missing@example.com", "password": "wrong"})
    assert response.status_code == 401


def test_protected_endpoint_requires_token(client):
    response = client.get("/api/v1/auth/me")
    assert response.status_code == 401


def test_protected_endpoint_accepts_access_cookie(client):
    login = client.post("/api/v1/auth/register", json={"email": "cookie-user@example.com", "password": "Password123!"})
    token = login.json()["access_token"]
    response = client.get("/api/v1/auth/me", cookies={"access_token": token})
    assert response.status_code == 200
    assert response.json()["email"] == "cookie-user@example.com"


def test_role_authorization(client):
    client.post("/api/v1/auth/register", json={"email": "employee@example.com", "password": "Password123!"})
    login = client.post("/api/v1/auth/login", json={"email": "employee@example.com", "password": "Password123!"})
    headers = {"Authorization": f"Bearer {login.json()['access_token']}"}
    response = client.post(
        "/api/v1/employees",
        headers=headers,
        json={
            "employee_code": "EMP-1",
            "first_name": "First",
            "last_name": "Last",
            "email": "emp1@example.com",
            "department": "Engineering",
            "designation": "Developer",
            "salary": "1000",
            "joining_date": "2026-01-01"
        },
    )
    assert response.status_code == 403
