from sqlalchemy import Select, select
from sqlalchemy.orm import Session

from app.models.project import Priority
from app.models.task import Task, TaskStatus
from app.utils.pagination import apply_sort, paginate


class TaskRepository:
    allowed_sort_fields = {"created_at", "due_date", "title", "priority", "status"}

    def __init__(self, db: Session) -> None:
        self.db = db

    def get(self, task_id: int) -> Task | None:
        return self.db.get(Task, task_id)

    def build_list_query(
        self,
        status: TaskStatus | None,
        priority: Priority | None,
        project_id: int | None,
        employee_id: int | None,
        sort_by: str,
        sort_order: str,
    ) -> Select[tuple[Task]]:
        statement = select(Task)
        if status:
            statement = statement.where(Task.status == status)
        if priority:
            statement = statement.where(Task.priority == priority)
        if project_id:
            statement = statement.where(Task.project_id == project_id)
        if employee_id:
            statement = statement.where(Task.assigned_employee_id == employee_id)
        return apply_sort(statement, Task, sort_by, sort_order, self.allowed_sort_fields)

    def paginate(self, statement: Select[tuple[Task]], page: int, page_size: int) -> tuple[list[Task], int]:
        return paginate(self.db, statement, page, page_size)

    def create(self, task: Task) -> Task:
        self.db.add(task)
        self.db.flush()
        self.db.refresh(task)
        return task

    def delete(self, task: Task) -> None:
        self.db.delete(task)

