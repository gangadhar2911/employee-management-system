from pydantic import BaseModel


class SalaryStructureCreate(BaseModel):
    employee_id: int
    basic_salary: float
    hra: float = 0
    allowance: float = 0
    bonus: float = 0
    tax: float = 0
    pf: float = 0


class SalaryStructureResponse(BaseModel):
    id: int
    employee_id: int
    basic_salary: float
    hra: float
    allowance: float
    bonus: float
    tax: float
    pf: float

    class Config:
        from_attributes = True