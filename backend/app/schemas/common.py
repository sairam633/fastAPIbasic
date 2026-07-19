from math import ceil
from typing import Generic, TypeVar

from pydantic import BaseModel, ConfigDict, Field

T = TypeVar("T")


class MessageResponse(BaseModel):
    success: bool = True
    message: str


class PaginatedResponse(BaseModel, Generic[T]):
    items: list[T]
    page: int
    page_size: int
    total: int
    total_pages: int

    @classmethod
    def create(cls, items: list[T], page: int, page_size: int, total: int) -> "PaginatedResponse[T]":
        return cls(items=items, page=page, page_size=page_size, total=total, total_pages=ceil(total / page_size) if total else 0)


class PaginationParams(BaseModel):
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=10, ge=1, le=100)


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

