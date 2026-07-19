from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.models.project import Priority, Project, ProjectStatus
from app.repositories.project_repository import ProjectRepository
from app.schemas.common import PaginatedResponse
from app.schemas.project import ProjectCreate, ProjectResponse, ProjectUpdate


class ProjectService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.repo = ProjectRepository(db)

    def list(self, page: int, page_size: int, search: str | None, status: ProjectStatus | None, priority: Priority | None, manager_id: int | None, sort_by: str, sort_order: str) -> PaginatedResponse[ProjectResponse]:
        query = self.repo.build_list_query(search, status, priority, manager_id, sort_by, sort_order)
        items, total = self.repo.paginate(query, page, page_size)
        return PaginatedResponse[ProjectResponse].create(items, page, page_size, total)

    def get(self, project_id: int) -> Project:
        project = self.repo.get(project_id)
        if not project:
            raise NotFoundError("Project not found")
        return project

    def create(self, payload: ProjectCreate) -> Project:
        data = payload.model_dump(exclude={"member_ids"})
        project = self.repo.create(Project(**data))
        self.repo.set_members(project, payload.member_ids)
        self.db.commit()
        self.db.refresh(project)
        return project

    def update(self, project_id: int, payload: ProjectUpdate) -> Project:
        project = self.get(project_id)
        data = payload.model_dump(exclude_unset=True)
        member_ids = data.pop("member_ids", None)
        for key, value in data.items():
            setattr(project, key, value)
        if member_ids is not None:
            self.repo.set_members(project, member_ids)
        self.db.commit()
        self.db.refresh(project)
        return project

    def delete(self, project_id: int) -> None:
        self.repo.delete(self.get(project_id))
        self.db.commit()

