from datetime import date, datetime

from pydantic import BaseModel, Field

from app.models.project import Priority
from app.models.task import TaskStatus
from app.schemas.common import ORMModel


class TaskBase(BaseModel):
    title: str = Field(min_length=2, max_length=200)
    description: str | None = None
    status: TaskStatus = TaskStatus.TODO
    priority: Priority = Priority.MEDIUM
    project_id: int
    assigned_employee_id: int | None = None
    due_date: date | None = None


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=200)
    description: str | None = None
    status: TaskStatus | None = None
    priority: Priority | None = None
    project_id: int | None = None
    assigned_employee_id: int | None = None
    due_date: date | None = None


class TaskStatusUpdate(BaseModel):
    status: TaskStatus


class TaskResponse(ORMModel):
    id: int
    title: str
    description: str | None
    status: TaskStatus
    priority: Priority
    project_id: int
    assigned_employee_id: int | None
    due_date: date | None
    created_at: datetime
    updated_at: datetime

