from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.employee import Employee
from app.models.attendance import Attendance
from app.models.product import Product

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/employees")
def employee_report(
    db: Session = Depends(get_db)
):

    total_employees = db.query(
        Employee
    ).count()

    employees = db.query(
        Employee
    ).all()

    return {
        "total_employees": total_employees,
        "employees": employees
    }

@router.get("/attendance")
def attendance_report(
    db: Session = Depends(get_db)
):

    total_records = db.query(
        Attendance
    ).count()

    checked_in = db.query(
        Attendance
    ).filter(
        Attendance.check_in != None
    ).count()

    checked_out = db.query(
        Attendance
    ).filter(
        Attendance.check_out != None
    ).count()

    return {
        "total_attendance_records": total_records,
        "checked_in": checked_in,
        "checked_out": checked_out
    }

@router.get("/inventory")
def inventory_report(
    db: Session = Depends(get_db)
):

    total_products = db.query(
        Product
    ).count()

    products = db.query(
        Product
    ).all()

    total_stock = 0

    for product in products:
        total_stock += product.quantity

    return {
        "total_products": total_products,
        "total_stock": total_stock,
        "products": products
    }