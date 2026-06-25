from pydantic import BaseModel


class AttendanceCreate(BaseModel):
    employee_id: int


class AttendanceResponse(BaseModel):
    id: int
    employee_id: int

    class Config:
        from_attributes = True