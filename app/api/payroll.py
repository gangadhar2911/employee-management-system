from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.salary_structure import SalaryStructure
from app.schemas.salary_structure import SalaryStructureCreate

router = APIRouter(
    prefix="/payroll",
    tags=["Payroll"]
)


@router.post("/salary-structure")
def create_salary_structure(
    salary: SalaryStructureCreate,
    db: Session = Depends(get_db)
):

    new_salary = SalaryStructure(
        employee_id=salary.employee_id,
        basic_salary=salary.basic_salary,
        hra=salary.hra,
        allowance=salary.allowance,
        deduction=salary.deduction
    )

    db.add(new_salary)
    db.commit()
    db.refresh(new_salary)

    return {
        "message": "Salary Structure Created",
        "data": new_salary
    }
@router.get("/generate/{employee_id}")
def generate_payroll(
    employee_id: int,
    db: Session = Depends(get_db)
):

    salary = db.query(
        SalaryStructure
    ).filter(
        SalaryStructure.employee_id == employee_id
    ).first()

    if not salary:
        return {
            "message": "Salary Structure Not Found"
        }

    gross_salary = (
        salary.basic_salary +
        salary.hra +
        salary.allowance
    )

    net_salary = (
        gross_salary -
        salary.deduction
    )
    

@router.get("/payslip/{employee_id}")
def generate_payslip(
    employee_id: int,
    db: Session = Depends(get_db)
):

    salary = db.query(
        SalaryStructure
    ).filter(
        SalaryStructure.employee_id == employee_id
    ).first()

    if not salary:
        return {
            "message": "Salary Structure Not Found"
        }

    gross_salary = (
        salary.basic_salary +
        salary.hra +
        salary.allowance
    )

    net_salary = (
        gross_salary -
        salary.deduction
    )

    return {
        "employee_id": employee_id,
        "basic_salary": salary.basic_salary,
        "hra": salary.hra,
        "allowance": salary.allowance,
        "deduction": salary.deduction,
        "gross_salary": gross_salary,
        "net_salary": net_salary,
        "month": "June",
        "year": "2026"
    }