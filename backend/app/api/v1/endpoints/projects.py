from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.orm import Session

from app.dependencies.auth import get_current_user, require_roles
from app.dependencies.database import get_db
from app.models.project import Priority, ProjectStatus
from app.models.user import User, UserRole
from app.schemas.common import PaginatedResponse, PaginationParams
from app.schemas.project import ProjectCreate, ProjectResponse, ProjectUpdate
from app.schemas.task import TaskResponse
from app.services.project_service import ProjectService
from app.services.task_service import TaskService
from app.utils.pagination import pagination_params

router = APIRouter(prefix="/projects", tags=["Projects"])


@router.get("", response_model=PaginatedResponse[ProjectResponse])
def list_projects(
    pagination: PaginationParams = Depends(pagination_params),
    search: str | None = None,
    project_status: ProjectStatus | None = Query(default=None, alias="status"),
    priority: Priority | None = None,
    manager_id: int | None = None,
    sort_by: str = "created_at",
    sort_order: str = "desc",
    _: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return ProjectService(db).list(pagination.page, pagination.page_size, search, project_status, priority, manager_id, sort_by, sort_order)


@router.get("/{project_id}", response_model=ProjectResponse)
def get_project(project_id: int, _: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return ProjectService(db).get(project_id)


@router.post("", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
def create_project(payload: ProjectCreate, _: User = Depends(require_roles(UserRole.ADMIN, UserRole.MANAGER)), db: Session = Depends(get_db)):
    return ProjectService(db).create(payload)


@router.patch("/{project_id}", response_model=ProjectResponse)
def update_project(project_id: int, payload: ProjectUpdate, _: User = Depends(require_roles(UserRole.ADMIN, UserRole.MANAGER)), db: Session = Depends(get_db)):
    return ProjectService(db).update(project_id, payload)


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(project_id: int, _: User = Depends(require_roles(UserRole.ADMIN)), db: Session = Depends(get_db)) -> Response:
    ProjectService(db).delete(project_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/{project_id}/tasks", response_model=PaginatedResponse[TaskResponse])
def project_tasks(project_id: int, pagination: PaginationParams = Depends(pagination_params), _: User = Depends(get_current_user), db: Session = Depends(get_db)):
    ProjectService(db).get(project_id)
    return TaskService(db).list(pagination.page, pagination.page_size, None, None, project_id, None, "created_at", "desc")

