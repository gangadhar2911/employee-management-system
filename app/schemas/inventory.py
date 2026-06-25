from pydantic import BaseModel


class InventoryCreate(BaseModel):
    product_id: int
    available_stock: int


class InventoryUpdate(BaseModel):
    available_stock: int


class InventoryResponse(BaseModel):
    id: int
    product_id: int
    available_stock: int

    class Config:
        from_attributes = True