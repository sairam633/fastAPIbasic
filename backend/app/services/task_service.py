from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.models.project import Priority
from app.models.task import Task, TaskStatus
from app.repositories.task_repository import TaskRepository
from app.schemas.common import PaginatedResponse
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate


class TaskService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.repo = TaskRepository(db)

    def list(self, page: int, page_size: int, status: TaskStatus | None, priority: Priority | None, project_id: int | None, employee_id: int | None, sort_by: str, sort_order: str) -> PaginatedResponse[TaskResponse]:
        query = self.repo.build_list_query(status, priority, project_id, employee_id, sort_by, sort_order)
        items, total = self.repo.paginate(query, page, page_size)
        return PaginatedResponse[TaskResponse].create(items, page, page_size, total)

    def get(self, task_id: int) -> Task:
        task = self.repo.get(task_id)
        if not task:
            raise NotFoundError("Task not found")
        return task

    def create(self, payload: TaskCreate) -> Task:
        task = self.repo.create(Task(**payload.model_dump()))
        self.db.commit()
        return task

    def update(self, task_id: int, payload: TaskUpdate) -> Task:
        task = self.get(task_id)
        for key, value in payload.model_dump(exclude_unset=True).items():
            setattr(task, key, value)
        self.db.commit()
        self.db.refresh(task)
        return task

    def update_status(self, task_id: int, status: TaskStatus) -> Task:
        task = self.get(task_id)
        task.status = status
        self.db.commit()
        self.db.refresh(task)
        return task

    def delete(self, task_id: int) -> None:
        self.repo.delete(self.get(task_id))
        self.db.commit()

