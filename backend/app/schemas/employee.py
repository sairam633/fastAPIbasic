from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, EmailStr, Field

from app.models.employee import EmployeeStatus
from app.schemas.common import ORMModel


class EmployeeBase(BaseModel):
    employee_code: str = Field(min_length=2, max_length=50)
    first_name: str = Field(min_length=1, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    phone: str | None = Field(default=None, max_length=30)
    department: str = Field(min_length=1, max_length=100)
    designation: str = Field(min_length=1, max_length=100)
    salary: Decimal = Field(gt=0)
    joining_date: date
    status: EmployeeStatus = EmployeeStatus.ACTIVE
    user_id: int | None = None


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=1, max_length=100)
    last_name: str | None = Field(default=None, min_length=1, max_length=100)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, max_length=30)
    department: str | None = Field(default=None, min_length=1, max_length=100)
    designation: str | None = Field(default=None, min_length=1, max_length=100)
    salary: Decimal | None = Field(default=None, gt=0)
    joining_date: date | None = None
    status: EmployeeStatus | None = None
    user_id: int | None = None


class EmployeeResponse(ORMModel):
    id: int
    employee_code: str
    first_name: str
    last_name: str
    email: EmailStr
    phone: str | None
    department: str
    designation: str
    salary: Decimal
    joining_date: date
    status: EmployeeStatus
    user_id: int | None
    created_at: datetime
    updated_at: datetime

