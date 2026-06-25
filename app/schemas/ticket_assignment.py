from pydantic import BaseModel, ConfigDict


class TicketAssignmentCreate(BaseModel):
    ticket_id: int
    employee_id: int


class TicketAssignmentResponse(BaseModel):
    id: int
    ticket_id: int
    employee_id: int

    model_config = ConfigDict(from_attributes=True)