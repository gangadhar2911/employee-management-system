from pydantic import BaseModel


class StockRequest(BaseModel):
    product_id: int
    quantity: int


class StockInRequest(BaseModel):
    product_id: int
    quantity: int


class StockOutRequest(BaseModel):
    product_id: int
    quantity: int


class StockResponse(BaseModel):
    status: bool
    message: str
    product_id: int
    current_stock: int

    class Config:
        from_attributes = True