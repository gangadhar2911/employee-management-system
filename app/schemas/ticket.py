from pydantic import BaseModel


class TicketCreate(BaseModel):
    title: str
    description: str
    category: str
    priority: str
    created_by: int


class TicketUpdate(BaseModel):
    title: str
    description: str
    category: str
    priority: str
    status: str


class TicketAssign(BaseModel):
    assigned_to: int


class TicketResponse(BaseModel):
    id: int
    title: str
    description: str
    category: str
    priority: str
    status: str

class TicketReassign(BaseModel):
    assigned_to: int

    class Config:
        from_attributes = True