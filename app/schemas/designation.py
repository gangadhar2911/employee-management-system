from pydantic import BaseModel

class DesignationCreate(BaseModel):
    name: str
    department_id: int