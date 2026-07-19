from pydantic import BaseModel


class NamedCount(BaseModel):
    name: str
    count: int


class DashboardStats(BaseModel):
    total_employees: int
    active_employees: int
    total_projects: int
    active_projects: int
    completed_projects: int
    total_tasks: int
    completed_tasks: int
    pending_tasks: int
    overdue_tasks: int
    task_completion_percentage: float
    employees_by_department: list[NamedCount]
    projects_by_status: list[NamedCount]
    tasks_by_status: list[NamedCount]

