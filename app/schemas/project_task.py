from datetime import date
from pydantic import BaseModel


class ProjectTaskCreate(BaseModel):
    project_id: int
    employee_id: int
    title: str
    description: str
    priority: str
    deadline: date


class ProjectTaskUpdate(BaseModel):
    title: str
    description: str
    priority: str
    status: str
    deadline: date


class ProjectTaskResponse(BaseModel):
    id: int
    project_id: int
    employee_id: int
    title: str
    description: str
    priority: str
    status: str

    class Config:
        from_attributes = True