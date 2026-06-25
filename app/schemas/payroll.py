from pydantic import BaseModel


class PayrollCreate(BaseModel):
    employee_id: int
    basic_salary: float
    hra: float = 0
    allowance: float = 0
    bonus: float = 0
    pf: float = 0
    tax: float = 0


class PayrollResponse(BaseModel):
    id: int
    employee_id: int
    net_salary: float

    class Config:
        from_attributes = True