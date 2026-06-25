from datetime import datetime
from fastapi import APIRouter

router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"]
)

attendance_records = []


@router.post("/checkin")
def check_in(employee_id: int):

    record = {
        "employee_id": employee_id,
        "check_in": datetime.now(),
        "check_out": None
    }

    attendance_records.append(record)

    return {
        "message": "Check In Successful",
        "data": record
    }


@router.post("/checkout")
def check_out(employee_id: int):

    for record in attendance_records:

        if (
            record["employee_id"] == employee_id
            and record["check_out"] is None
        ):
            record["check_out"] = datetime.now()

            return {
                "message": "Check Out Successful",
                "data": record
            }

    return {
        "message": "Attendance record not found"
    }


@router.get("/report")
def attendance_report():

    return {
        "total_records": len(attendance_records),
        "data": attendance_records
    }