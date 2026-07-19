from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, NotFoundError
from app.models.employee import Employee, EmployeeStatus
from app.repositories.employee_repository import EmployeeRepository
from app.schemas.common import PaginatedResponse
from app.schemas.employee import EmployeeCreate, EmployeeResponse, EmployeeUpdate


class EmployeeService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.repo = EmployeeRepository(db)

    def list(self, page: int, page_size: int, search: str | None, department: str | None, status: EmployeeStatus | None, sort_by: str, sort_order: str) -> PaginatedResponse[EmployeeResponse]:
        query = self.repo.build_list_query(search, department, status, sort_by, sort_order)
        items, total = self.repo.paginate(query, page, page_size)
        return PaginatedResponse[EmployeeResponse].create(items, page, page_size, total)

    def get(self, employee_id: int) -> Employee:
        employee = self.repo.get(employee_id)
        if not employee:
            raise NotFoundError("Employee not found")
        return employee

    def create(self, payload: EmployeeCreate) -> Employee:
        if self.repo.get_by_email(payload.email):
            raise ConflictError("Employee email already exists")
        if self.repo.get_by_code(payload.employee_code):
            raise ConflictError("Employee code already exists")
        employee = self.repo.create(Employee(**payload.model_dump()))
        self.db.commit()
        return employee

    def update(self, employee_id: int, payload: EmployeeUpdate) -> Employee:
        employee = self.get(employee_id)
        for key, value in payload.model_dump(exclude_unset=True).items():
            setattr(employee, key, value)
        self.db.commit()
        self.db.refresh(employee)
        return employee

    def delete(self, employee_id: int) -> None:
        employee = self.get(employee_id)
        self.repo.delete(employee)
        self.db.commit()

