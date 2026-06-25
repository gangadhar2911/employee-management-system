# app/api/ticket_assignment.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.ticket_assignment import TicketAssignment

from app.schemas.ticket_assignment import (
    TicketAssignmentCreate
)

router = APIRouter(
    prefix="/ticket-assignments",
    tags=["Ticket Assignments"]
)


@router.post("/")
def assign_ticket(
    data: TicketAssignmentCreate,
    db: Session = Depends(get_db)
):

    assignment = TicketAssignment(
        ticket_id=data.ticket_id,
        employee_id=data.employee_id
    )

    db.add(assignment)
    db.commit()
    db.refresh(assignment)

    return assignment


@router.get("/")
def get_assignments(
    db: Session = Depends(get_db)
):
    return db.query(
        TicketAssignment
    ).all()