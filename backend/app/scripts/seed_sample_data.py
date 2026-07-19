from datetime import date, timedelta

from app.db.session import create_session
from app.models.employee import Employee
from app.models.project import Priority, Project, ProjectStatus
from app.models.task import Task
from app.models.user import UserRole
from app.repositories.user_repository import UserRepository


def main() -> None:
    db = create_session()
    try:
        admin = next((u for u in UserRepository(db).list() if u.role == UserRole.ADMIN), None)
        if not admin:
            raise RuntimeError("Create an admin first with python -m app.scripts.create_admin")
        employee = Employee(
            employee_code="EMP-1001",
            first_name="Sai",
            last_name="Kumar",
            email="sai.employee@example.com",
            phone="9999999999",
            department="Engineering",
            designation="Backend Developer",
            salary=90000,
            joining_date=date.today(),
        )
        project = Project(
            name="FastAPI Migration",
            description="Internal learning project",
            status=ProjectStatus.ACTIVE,
            priority=Priority.HIGH,
            start_date=date.today(),
            manager_id=admin.id,
            members=[employee],
        )
        task = Task(title="Build auth flow", project=project, assigned_employee=employee, due_date=date.today() + timedelta(days=7))
        db.add_all([employee, project, task])
        db.commit()
        print("Sample data created")
    finally:
        db.close()


if __name__ == "__main__":
    main()

