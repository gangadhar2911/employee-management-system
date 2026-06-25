# app/api/ticket.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.ticket import Ticket
from app.schemas.ticket import TicketCreate

router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"]
)


@router.post("/")
def create_ticket(
    ticket: TicketCreate,
    db: Session = Depends(get_db)
):
    new_ticket = Ticket(
        title=ticket.title,
        description=ticket.description,
        priority=ticket.priority
    )

    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)

    return new_ticket


@router.get("/")
def get_tickets(
    db: Session = Depends(get_db)
):
    return db.query(Ticket).all()

@router.put("/resolve/{ticket_id}")
def resolve_ticket(
    ticket_id: int,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if not ticket:
        return {
            "message": "Ticket Not Found"
        }

    ticket.status = "Resolved"

    db.commit()

    return {
        "message": "Ticket Resolved Successfully"
    }