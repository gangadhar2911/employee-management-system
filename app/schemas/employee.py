from pydantic import BaseModel
from datetime import date
from sqlalchemy import Column, Boolean

is_deleted = Column(
    Boolean,
    default=False
)

class EmployeeCreate(BaseModel):
    employee_code: str
    name: str
    email: str
    phone: str
    department_id: int
    designation_id: int
    salary: float
    joining_date: date


class EmployeeResponse(BaseModel):
    id: int
    full_name: str
    email: str

    class Config:
        from_attributes = True