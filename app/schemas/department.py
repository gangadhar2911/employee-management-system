from pydantic import BaseModel
from sqlalchemy import Column, Boolean

is_deleted = Column(
    Boolean,
    default=False
)

class DepartmentCreate(BaseModel):
    name: str


class DepartmentResponse(BaseModel):
    id: int
    name: str

class Config:
        from_attributes = True

class DepartmentUpdate(BaseModel):
    name: str