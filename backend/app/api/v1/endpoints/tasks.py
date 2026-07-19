from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.orm import Session

from app.dependencies.auth import get_current_user, require_roles
from app.dependencies.database import get_db
from app.models.project import Priority
from app.models.task import TaskStatus
from app.models.user import User, UserRole
from app.schemas.common import PaginatedResponse, PaginationParams
from app.schemas.task import TaskCreate, TaskResponse, TaskStatusUpdate, TaskUpdate
from app.services.task_service import TaskService
from app.utils.pagination import pagination_params

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.get("", response_model=PaginatedResponse[TaskResponse])
def list_tasks(
    pagination: PaginationParams = Depends(pagination_params),
    task_status: TaskStatus | None = Query(default=None, alias="status"),
    priority: Priority | None = None,
    project_id: int | None = None,
    employee_id: int | None = None,
    sort_by: str = "created_at",
    sort_order: str = "desc",
    _: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return TaskService(db).list(pagination.page, pagination.page_size, task_status, priority, project_id, employee_id, sort_by, sort_order)


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, _: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return TaskService(db).get(task_id)


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, _: User = Depends(require_roles(UserRole.ADMIN, UserRole.MANAGER)), db: Session = Depends(get_db)):
    return TaskService(db).create(payload)


@router.patch("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, payload: TaskUpdate, _: User = Depends(require_roles(UserRole.ADMIN, UserRole.MANAGER)), db: Session = Depends(get_db)):
    return TaskService(db).update(task_id, payload)


@router.patch("/{task_id}/status", response_model=TaskResponse)
def update_task_status(task_id: int, payload: TaskStatusUpdate, _: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return TaskService(db).update_status(task_id, payload.status)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, _: User = Depends(require_roles(UserRole.ADMIN, UserRole.MANAGER)), db: Session = Depends(get_db)) -> Response:
    TaskService(db).delete(task_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

