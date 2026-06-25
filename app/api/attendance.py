from datetime import datetime
from datetime import date

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.employee import Employee
from app.models.attendance import Attendance

from app.schemas.attendance import (
    AttendanceCheckIn,
    AttendanceCheckOut
)

router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"]
)


@router.post("/check-in")
def check_in(
    data: AttendanceCheckIn,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.id == data.employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
        )

    existing = db.query(Attendance).filter(
        Attendance.employee_id == data.employee_id,
        Attendance.attendance_date == date.today()
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Already Checked In"
        )

    attendance = Attendance(
        employee_id=data.employee_id,
        attendance_date=date.today(),
        check_in=datetime.now()
    )

    db.add(attendance)
    db.commit()

    return {
        "message": "Check-In Successful"
    }


@router.post("/check-out")
def check_out(
    data: AttendanceCheckOut,
    db: Session = Depends(get_db)
):

    attendance = db.query(Attendance).filter(
        Attendance.employee_id == data.employee_id,
        Attendance.attendance_date == date.today()
    ).first()

    if not attendance:
        raise HTTPException(
            status_code=404,
            detail="Check-In Not Found"
        )

    attendance.check_out = datetime.now()

    db.commit()

    return {
        "message": "Check-Out Successful"
    }


@router.get("/report")
def attendance_report(
    db: Session = Depends(get_db)
):
    return db.query(Attendance).all()