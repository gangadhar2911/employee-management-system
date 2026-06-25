from datetime import date
from pydantic import BaseModel
from sqlalchemy import Column, Boolean

is_deleted = Column(
    Boolean,
    default=False
)

class ProjectCreate(BaseModel):
    project_name: str
    description: str
    start_date: date
    end_date: date
    status: str

class ProjectResponse(ProjectCreate):
    id: int

    class Config:
        from_attributes = True