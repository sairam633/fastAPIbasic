from typing import Any

from fastapi import Query
from sqlalchemy import Select, func, select
from sqlalchemy.orm import Session

from app.schemas.common import PaginationParams


def pagination_params(page: int = Query(1, ge=1), page_size: int = Query(10, ge=1, le=100)) -> PaginationParams:
    return PaginationParams(page=page, page_size=page_size)


def paginate(db: Session, statement: Select[Any], page: int, page_size: int) -> tuple[list[Any], int]:
    total_statement = select(func.count()).select_from(statement.order_by(None).subquery())
    total = db.scalar(total_statement) or 0
    items = list(db.scalars(statement.offset((page - 1) * page_size).limit(page_size)).all())
    return items, total


def apply_sort(statement: Select[Any], model: Any, sort_by: str, sort_order: str, allowed_fields: set[str]) -> Select[Any]:
    if sort_by not in allowed_fields:
        sort_by = "created_at"
    column = getattr(model, sort_by)
    return statement.order_by(column.desc() if sort_order.lower() == "desc" else column.asc())

