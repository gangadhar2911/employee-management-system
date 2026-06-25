from pydantic import BaseModel


class PayslipResponse(BaseModel):
    employee_id: int
    basic_salary: float
    hra: float
    allowance: float
    bonus: float
    pf: float
    tax: float
    net_salary: float

    class Config:
        from_attributes = True