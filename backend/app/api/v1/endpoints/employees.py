from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.orm import Session

from app.dependencies.auth import get_current_user, require_roles
from app.dependencies.database import get_db
from app.models.employee import EmployeeStatus
from app.models.user import User, UserRole
from app.schemas.common import PaginatedResponse, PaginationParams
from app.schemas.employee import EmployeeCreate, EmployeeResponse, EmployeeUpdate
from app.schemas.task import TaskResponse
from app.services.employee_service import EmployeeService
from app.services.task_service import TaskService
from app.utils.pagination import pagination_params

router = APIRouter(prefix="/employees", tags=["Employees"])


@router.get("", response_model=PaginatedResponse[EmployeeResponse])
def list_employees(
    pagination: PaginationParams = Depends(pagination_params),
    search: str | None = None,
    department: str | None = None,
    employee_status: EmployeeStatus | None = Query(default=None, alias="status"),
    sort_by: str = "created_at",
    sort_order: str = "desc",
    _: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return EmployeeService(db).list(pagination.page, pagination.page_size, search, department, employee_status, sort_by, sort_order)


@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int, _: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return EmployeeService(db).get(employee_id)


@router.get("/{employee_id}/tasks", response_model=PaginatedResponse[TaskResponse])
def employee_tasks(employee_id: int, pagination: PaginationParams = Depends(pagination_params), _: User = Depends(get_current_user), db: Session = Depends(get_db)):
    EmployeeService(db).get(employee_id)
    return TaskService(db).list(pagination.page, pagination.page_size, None, None, None, employee_id, "created_at", "desc")


@router.post("", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(payload: EmployeeCreate, _: User = Depends(require_roles(UserRole.ADMIN, UserRole.MANAGER)), db: Session = Depends(get_db)):
    return EmployeeService(db).create(payload)


@router.patch("/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, payload: EmployeeUpdate, _: User = Depends(require_roles(UserRole.ADMIN, UserRole.MANAGER)), db: Session = Depends(get_db)):
    return EmployeeService(db).update(employee_id, payload)


@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_employee(employee_id: int, _: User = Depends(require_roles(UserRole.ADMIN)), db: Session = Depends(get_db)) -> Response:
    EmployeeService(db).delete(employee_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
