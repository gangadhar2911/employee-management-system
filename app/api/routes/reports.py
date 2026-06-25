from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.employee import Employee
from app.models.attendance import Attendance
from app.models.leave import Leave
from app.models.product import Product

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/employees")
def employee_report(
    db: Session = Depends(get_db)
):
    employees = db.query(Employee).filter(
        Employee.is_deleted == False
    ).all()

    return {
        "total_employees": len(employees),
        "employees": employees
    }


@router.get("/attendance")
def attendance_report(
    db: Session = Depends(get_db)
):
    attendance = db.query(
        Attendance
    ).all()

    return {
        "total_records": len(attendance),
        "attendance": attendance
    }


@router.get("/leave")
def leave_report(
    db: Session = Depends(get_db)
):
    leaves = db.query(
        Leave
    ).all()

    return {
        "total_leaves": len(leaves),
        "leaves": leaves
    }


@router.get("/inventory")
def inventory_report(
    db: Session = Depends(get_db)
):
    products = db.query(
        Product
    ).all()

    return {
        "total_products": len(products),
        "products": products
    }