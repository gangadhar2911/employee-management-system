from pydantic import BaseModel, EmailStr


class ClientCreate(BaseModel):
    company_name: str
    contact_person: str
    email: EmailStr
    phone: str
    address: str


class ClientUpdate(BaseModel):
    company_name: str
    contact_person: str
    email: EmailStr
    phone: str
    address: str


class ClientResponse(BaseModel):
    id: int
    company_name: str
    contact_person: str
    email: str
    phone: str
    address: str

    class Config:
        from_attributes = True