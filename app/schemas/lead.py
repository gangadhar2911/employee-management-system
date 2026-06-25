from pydantic import BaseModel, EmailStr


class LeadCreate(BaseModel):
    client_id: int
    name: str
    email: EmailStr
    phone: str
    source: str


class LeadUpdate(BaseModel):
    name: str
    email: EmailStr
    phone: str
    source: str
    status: str


class LeadAssign(BaseModel):
    assigned_to: int


class LeadResponse(BaseModel):
    id: int
    client_id: int
    name: str
    email: str
    phone: str
    source: str
    status: str
    assigned_to: int | None

    class Config:
        from_attributes = True