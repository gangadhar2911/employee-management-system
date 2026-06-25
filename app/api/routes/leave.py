from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.leave import Leave

from app.schemas.leave import (
    LeaveCreate,
    LeaveResponse
)

router = APIRouter(
    prefix="/leave",
    tags=["Leave Management"]
)


@router.post("/", response_model=LeaveResponse)
def create_leave_request(
    payload: LeaveCreate,
    db: Session = Depends(get_db)
):

    leave = Leave(
        employee_id=payload.employee_id,
        leave_type=payload.leave_type,
        start_date=payload.start_date,
        end_date=payload.end_date,
        reason=payload.reason
    )

    db.add(leave)
    db.commit()
    db.refresh(leave)

    return leave


@router.get("/")
def get_leave_requests(
    db: Session = Depends(get_db)
):

    return db.query(Leave).all()


@router.get("/{leave_id}")
def get_leave(
    leave_id: int,
    db: Session = Depends(get_db)
):

    leave = (
        db.query(Leave)
        .filter(Leave.id == leave_id)
        .first()
    )

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )

    return leave


@router.put("/approve/{leave_id}")
def approve_leave(
    leave_id: int,
    db: Session = Depends(get_db)
):

    leave = (
        db.query(Leave)
        .filter(Leave.id == leave_id)
        .first()
    )

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )

    leave.status = "Approved"

    db.commit()
    db.refresh(leave)

    return {
        "status": True,
        "message": "Leave approved successfully",
        "leave_id": leave.id
    }


@router.put("/reject/{leave_id}")
def reject_leave(
    leave_id: int,
    db: Session = Depends(get_db)
):

    leave = (
        db.query(Leave)
        .filter(Leave.id == leave_id)
        .first()
    )

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )

    leave.status = "Rejected"

    db.commit()
    db.refresh(leave)

    return {
        "status": True,
        "message": "Leave rejected successfully",
        "leave_id": leave.id
    }


@router.delete("/{leave_id}")
def delete_leave(
    leave_id: int,
    db: Session = Depends(get_db)
):

    leave = (
        db.query(Leave)
        .filter(Leave.id == leave_id)
        .first()
    )

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )

    db.delete(leave)
    db.commit()

    return {
        "status": True,
        "message": "Leave deleted successfully"
    }