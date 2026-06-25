from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate
from sqlalchemy import or_
from app.models.leave import Leave

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)

@router.post("/")
def create_employee(
    request: EmployeeCreate,
    db: Session = Depends(get_db)
):
    employee = Employee(**request.dict())

    db.add(employee)
    db.commit()
    db.refresh(employee)

    return employee


@router.get("/")
def get_employees(
    db: Session = Depends(get_db)
):
    return db.query(Employee).all()

@router.get("/search")
def search_employees(
    keyword: str,
    db: Session = Depends(get_db)
):
    employees = db.query(Employee).filter(
        or_(
            Employee.name.ilike(f"%{keyword}%"),
            Employee.email.ilike(f"%{keyword}%")
        )
    ).all()

    return employees

@router.get("/paginated")
def get_employees_paginated(
    page: int = 1,
    size: int = 5,
    db: Session = Depends(get_db)
):
    skip = (page - 1) * size

    employees = (
        db.query(Employee)
        .offset(skip)
        .limit(size)
        .all()
    )

    total = db.query(Employee).count()

    return {
        "page": page,
        "size": size,
        "total_records": total,
        "data": employees
    }

@router.get("/leaves")
def leave_report(
    db: Session = Depends(get_db)
):

    total_leaves = db.query(
        Leave
    ).count()

    approved = db.query(
        Leave
    ).filter(
        Leave.status == "Approved"
    ).count()

    pending = db.query(
        Leave
    ).filter(
        Leave.status == "Pending"
    ).count()

    rejected = db.query(
        Leave
    ).filter(
        Leave.status == "Rejected"
    ).count()

    return {
        "total_leaves": total_leaves,
        "approved": approved,
        "pending": pending,
        "rejected": rejected
    }