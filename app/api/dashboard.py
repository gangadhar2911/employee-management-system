from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.employee import Employee
from app.models.department import Department
from app.models.designation import Designation
from app.models.leave import Leave

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("/admin")
def admin_dashboard(
    db: Session = Depends(get_db)
):

    total_employees = db.query(Employee).count()

    total_departments = db.query(Department).count()

    total_designations = db.query(Designation).count()

    pending_leaves = db.query(Leave).filter(
        Leave.status == "Pending"
    ).count()

    return {
        "total_employees": total_employees,
        "total_departments": total_departments,
        "total_designations": total_designations,
        "pending_leaves": pending_leaves
    }

@router.get("/hr")
def hr_dashboard(
    db: Session = Depends(get_db)
):

    employees = db.query(Employee).count()

    pending_leaves = db.query(Leave).filter(
        Leave.status == "Pending"
    ).count()

    approved_leaves = db.query(Leave).filter(
        Leave.status == "Approved"
    ).count()

    rejected_leaves = db.query(Leave).filter(
        Leave.status == "Rejected"
    ).count()

    return {
        "employees": employees,
        "pending_leaves": pending_leaves,
        "approved_leaves": approved_leaves,
        "rejected_leaves": rejected_leaves
    }

