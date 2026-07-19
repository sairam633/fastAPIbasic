def employee_payload(code="EMP-1", email="emp1@example.com"):
    return {
        "employee_code": code,
        "first_name": "First",
        "last_name": "Last",
        "email": email,
        "department": "Engineering",
        "designation": "Developer",
        "salary": "1000",
        "joining_date": "2026-01-01"
    }


def test_employee_creation_and_retrieval(client, admin_headers):
    created = client.post("/api/v1/employees", headers=admin_headers, json=employee_payload())
    assert created.status_code == 201
    employee_id = created.json()["id"]
    found = client.get(f"/api/v1/employees/{employee_id}", headers=admin_headers)
    assert found.status_code == 200
    assert found.json()["employee_code"] == "EMP-1"


def test_duplicate_employee_handling(client, admin_headers):
    assert client.post("/api/v1/employees", headers=admin_headers, json=employee_payload()).status_code == 201
    duplicate = client.post("/api/v1/employees", headers=admin_headers, json=employee_payload())
    assert duplicate.status_code == 409


def test_project_creation(client, admin_headers):
    created = client.post(
        "/api/v1/projects",
        headers=admin_headers,
        json={
            "name": "Migration",
            "description": "FastAPI migration",
            "status": "active",
            "priority": "high",
            "start_date": "2026-01-01",
            "manager_id": 1,
            "member_ids": []
        },
    )
    assert created.status_code == 201
    assert created.json()["name"] == "Migration"


def test_task_creation(client, admin_headers):
    project = client.post(
        "/api/v1/projects",
        headers=admin_headers,
        json={"name": "Tasks Project", "status": "active", "priority": "medium", "start_date": "2026-01-01", "manager_id": 1, "member_ids": []},
    )
    response = client.post(
        "/api/v1/tasks",
        headers=admin_headers,
        json={"title": "Build tests", "project_id": project.json()["id"], "priority": "high"},
    )
    assert response.status_code == 201
    assert response.json()["title"] == "Build tests"


def test_pagination(client, admin_headers):
    for index in range(3):
        client.post("/api/v1/employees", headers=admin_headers, json=employee_payload(f"EMP-{index}", f"emp{index}@example.com"))
    response = client.get("/api/v1/employees?page=1&page_size=2", headers=admin_headers)
    assert response.status_code == 200
    body = response.json()
    assert len(body["items"]) == 2
    assert body["total"] == 3

