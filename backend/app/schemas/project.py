from datetime import date, datetime

from pydantic import BaseModel, Field, model_validator

from app.models.project import Priority, ProjectStatus
from app.schemas.common import ORMModel


class ProjectBase(BaseModel):
    name: str = Field(min_length=2, max_length=200)
    description: str | None = None
    status: ProjectStatus = ProjectStatus.PLANNING
    priority: Priority = Priority.MEDIUM
    start_date: date
    end_date: date | None = None
    manager_id: int
    member_ids: list[int] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_dates(self) -> "ProjectBase":
        if self.end_date and self.end_date < self.start_date:
            raise ValueError("end_date must be after start_date")
        return self


class ProjectCreate(ProjectBase):
    pass


class ProjectUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=200)
    description: str | None = None
    status: ProjectStatus | None = None
    priority: Priority | None = None
    start_date: date | None = None
    end_date: date | None = None
    manager_id: int | None = None
    member_ids: list[int] | None = None


class ProjectResponse(ORMModel):
    id: int
    name: str
    description: str | None
    status: ProjectStatus
    priority: Priority
    start_date: date
    end_date: date | None
    manager_id: int
    created_at: datetime
    updated_at: datetime

