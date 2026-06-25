from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.timesheet import Timesheet
from app.models.employee import Employee
from app.models.project import Project

from app.schemas.timesheet import (
    TimesheetCreate,
    TimesheetResponse
)

router = APIRouter(
    prefix="/timesheets",
    tags=["Timesheets"]
)


@router.post("/", response_model=TimesheetResponse)
def create_timesheet(
    payload: TimesheetCreate,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.id == payload.employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    project = db.query(Project).filter(
        Project.id == payload.project_id
    ).first()

    if not project:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    timesheet = Timesheet(
        **payload.model_dump()
    )

    db.add(timesheet)
    db.commit()
    db.refresh(timesheet)

    return timesheet


@router.get("/")
def get_timesheets(
    db: Session = Depends(get_db)
):
    return db.query(Timesheet).all()


@router.get("/{timesheet_id}")
def get_timesheet(
    timesheet_id: int,
    db: Session = Depends(get_db)
):

    timesheet = db.query(Timesheet).filter(
        Timesheet.id == timesheet_id
    ).first()

    if not timesheet:
        raise HTTPException(
            status_code=404,
            detail="Timesheet not found"
        )

    return timesheet


@router.get("/employee/{employee_id}")
def employee_timesheets(
    employee_id: int,
    db: Session = Depends(get_db)
):

    return db.query(Timesheet).filter(
        Timesheet.employee_id == employee_id
    ).all()