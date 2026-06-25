from pydantic import BaseModel, EmailStr


class SupplierCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str
    address: str


class SupplierUpdate(BaseModel):
    name: str
    email: EmailStr
    phone: str
    address: str


class SupplierResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: str
    address: str

    class Config:
        from_attributes = True