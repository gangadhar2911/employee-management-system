from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.leave import Leave
from app.models.employee import Employee

from app.schemas.leave import LeaveCreate

router = APIRouter(
    prefix="/leave",
    tags=["Leave Management"]
)

@router.post("/apply")
def apply_leave(
    leave: LeaveCreate,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.id == leave.employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
        )

    new_leave = Leave(
        employee_id=leave.employee_id,
        leave_type=leave.leave_type,
        from_date=leave.from_date,
        to_date=leave.to_date,
        reason=leave.reason,
        status="Pending"
    )

    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)

    return {
        "message": "Leave Applied Successfully",
        "leave_id": new_leave.id
    }


@router.post("/apply")
def apply_leave(
    leave: LeaveCreate,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.id == leave.employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
        )

    new_leave = Leave(
        employee_id=leave.employee_id,
        leave_type=leave.leave_type,
        from_date=leave.from_date,
        to_date=leave.to_date,
        reason=leave.reason,
        status="Pending"
    )

    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)

    return {
        "message": "Leave Applied Successfully",
        "leave_id": new_leave.id
    }

@router.get("/")
def get_all_leaves(
    db: Session = Depends(get_db)
):
    return db.query(Leave).all()


@router.put("/approve/{leave_id}")
def approve_leave(
    leave_id: int,
    db: Session = Depends(get_db)
):

    leave = db.query(Leave).filter(
        Leave.id == leave_id
    ).first()

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave Not Found"
        )

    leave.status = "Approved"

    db.commit()

    return {
        "message": "Leave Approved"
    }


@router.put("/reject/{leave_id}")
def reject_leave(
    leave_id: int,
    db: Session = Depends(get_db)
):

    leave = db.query(Leave).filter(
        Leave.id == leave_id
    ).first()

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave Not Found"
        )

    leave.status = "Rejected"

    db.commit()

    return {
        "message": "Leave Rejected"
    }