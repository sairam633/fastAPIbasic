from sqlalchemy import Select, or_, select
from sqlalchemy.orm import Session

from app.models.employee import Employee, EmployeeStatus
from app.utils.pagination import apply_sort, paginate


class EmployeeRepository:
    allowed_sort_fields = {"created_at", "first_name", "last_name", "department", "joining_date", "salary"}

    def __init__(self, db: Session) -> None:
        self.db = db

    def get(self, employee_id: int) -> Employee | None:
        return self.db.get(Employee, employee_id)

    def get_by_email(self, email: str) -> Employee | None:
        return self.db.scalar(select(Employee).where(Employee.email == email))

    def get_by_code(self, code: str) -> Employee | None:
        return self.db.scalar(select(Employee).where(Employee.employee_code == code))

    def build_list_query(
        self,
        search: str | None,
        department: str | None,
        status: EmployeeStatus | None,
        sort_by: str,
        sort_order: str,
    ) -> Select[tuple[Employee]]:
        statement = select(Employee)
        if search:
            pattern = f"%{search}%"
            statement = statement.where(
                or_(
                    Employee.first_name.ilike(pattern),
                    Employee.last_name.ilike(pattern),
                    Employee.email.ilike(pattern),
                    Employee.employee_code.ilike(pattern),
                )
            )
        if department:
            statement = statement.where(Employee.department == department)
        if status:
            statement = statement.where(Employee.status == status)
        return apply_sort(statement, Employee, sort_by, sort_order, self.allowed_sort_fields)

    def paginate(self, statement: Select[tuple[Employee]], page: int, page_size: int) -> tuple[list[Employee], int]:
        return paginate(self.db, statement, page, page_size)

    def create(self, employee: Employee) -> Employee:
        self.db.add(employee)
        self.db.flush()
        self.db.refresh(employee)
        return employee

    def delete(self, employee: Employee) -> None:
        self.db.delete(employee)

