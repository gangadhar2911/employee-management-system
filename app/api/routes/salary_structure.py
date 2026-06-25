from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.employee import Employee
from app.models.salary_structure import SalaryStructure

from app.schemas.salary_structure import (
    SalaryStructureCreate,
    SalaryStructureResponse
)

router = APIRouter(
    prefix="/salary-structure",
    tags=["Salary Structure"]
)


@router.post("/", response_model=SalaryStructureResponse)
def create_salary_structure(
    payload: SalaryStructureCreate,
    db: Session = Depends(get_db)
):

    employee = (
        db.query(Employee)
        .filter(Employee.id == payload.employee_id)
        .first()
    )

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    salary = SalaryStructure(
        employee_id=payload.employee_id,
        basic_salary=payload.basic_salary,
        hra=payload.hra,
        allowance=payload.allowance,
        bonus=payload.bonus,
        tax=payload.tax,
        pf=payload.pf
    )

    db.add(salary)
    db.commit()
    db.refresh(salary)

    return salary


@router.get("/", response_model=list[SalaryStructureResponse])
def get_salary_structures(
    db: Session = Depends(get_db)
):
    return db.query(SalaryStructure).all()