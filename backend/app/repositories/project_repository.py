from sqlalchemy import Select, select
from sqlalchemy.orm import Session, selectinload

from app.models.employee import Employee
from app.models.project import Priority, Project, ProjectStatus
from app.utils.pagination import apply_sort, paginate


class ProjectRepository:
    allowed_sort_fields = {"created_at", "name", "start_date", "end_date", "priority", "status"}

    def __init__(self, db: Session) -> None:
        self.db = db

    def get(self, project_id: int) -> Project | None:
        return self.db.scalar(select(Project).options(selectinload(Project.members)).where(Project.id == project_id))

    def build_list_query(
        self,
        search: str | None,
        status: ProjectStatus | None,
        priority: Priority | None,
        manager_id: int | None,
        sort_by: str,
        sort_order: str,
    ) -> Select[tuple[Project]]:
        statement = select(Project)
        if search:
            statement = statement.where(Project.name.ilike(f"%{search}%"))
        if status:
            statement = statement.where(Project.status == status)
        if priority:
            statement = statement.where(Project.priority == priority)
        if manager_id:
            statement = statement.where(Project.manager_id == manager_id)
        return apply_sort(statement, Project, sort_by, sort_order, self.allowed_sort_fields)

    def paginate(self, statement: Select[tuple[Project]], page: int, page_size: int) -> tuple[list[Project], int]:
        return paginate(self.db, statement, page, page_size)

    def create(self, project: Project) -> Project:
        self.db.add(project)
        self.db.flush()
        self.db.refresh(project)
        return project

    def set_members(self, project: Project, member_ids: list[int]) -> None:
        project.members = list(self.db.scalars(select(Employee).where(Employee.id.in_(member_ids))).all()) if member_ids else []

    def delete(self, project: Project) -> None:
        self.db.delete(project)

