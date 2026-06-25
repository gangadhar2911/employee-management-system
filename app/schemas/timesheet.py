from datetime import date
from pydantic import BaseModel


class TimesheetCreate(BaseModel):
    employee_id: int
    project_id: int
    work_date: date
    hours_worked: float
    remarks: str


class TimesheetResponse(BaseModel):
    id: int
    employee_id: int
    project_id: int
    work_date: date
    hours_worked: float
    remarks: str

    class Config:
        from_attributes = True