from datetime import date

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.employee import Employee, EmployeeStatus
from app.models.project import Project, ProjectStatus
from app.models.task import Task, TaskStatus
from app.schemas.dashboard import DashboardStats, NamedCount


class DashboardService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def stats(self) -> DashboardStats:
        total_tasks = self.db.scalar(select(func.count(Task.id))) or 0
        completed_tasks = self.db.scalar(select(func.count(Task.id)).where(Task.status == TaskStatus.COMPLETED)) or 0
        grouped_departments = self.db.execute(select(Employee.department, func.count(Employee.id)).group_by(Employee.department)).all()
        grouped_projects = self.db.execute(select(Project.status, func.count(Project.id)).group_by(Project.status)).all()
        grouped_tasks = self.db.execute(select(Task.status, func.count(Task.id)).group_by(Task.status)).all()
        return DashboardStats(
            total_employees=self.db.scalar(select(func.count(Employee.id))) or 0,
            active_employees=self.db.scalar(select(func.count(Employee.id)).where(Employee.status == EmployeeStatus.ACTIVE)) or 0,
            total_projects=self.db.scalar(select(func.count(Project.id))) or 0,
            active_projects=self.db.scalar(select(func.count(Project.id)).where(Project.status == ProjectStatus.ACTIVE)) or 0,
            completed_projects=self.db.scalar(select(func.count(Project.id)).where(Project.status == ProjectStatus.COMPLETED)) or 0,
            total_tasks=total_tasks,
            completed_tasks=completed_tasks,
            pending_tasks=self.db.scalar(select(func.count(Task.id)).where(Task.status.in_([TaskStatus.TODO, TaskStatus.IN_PROGRESS, TaskStatus.BLOCKED]))) or 0,
            overdue_tasks=self.db.scalar(select(func.count(Task.id)).where(Task.due_date < date.today(), Task.status != TaskStatus.COMPLETED)) or 0,
            task_completion_percentage=round((completed_tasks / total_tasks) * 100, 2) if total_tasks else 0,
            employees_by_department=[NamedCount(name=row[0], count=row[1]) for row in grouped_departments],
            projects_by_status=[NamedCount(name=row[0].value, count=row[1]) for row in grouped_projects],
            tasks_by_status=[NamedCount(name=row[0].value, count=row[1]) for row in grouped_tasks],
        )

