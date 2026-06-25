from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.ticket import Ticket

from app.schemas.ticket import (
    TicketCreate,
    TicketUpdate,
    TicketAssign,
    TicketReassign
)

router = APIRouter(
    prefix="/tickets",
    tags=["Support Tickets"]
)


# =====================================
# CREATE TICKET
# =====================================
@router.post("/")
def create_ticket(
    payload: TicketCreate,
    db: Session = Depends(get_db)
):

    ticket = Ticket(
        **payload.model_dump()
    )

    db.add(ticket)
    db.commit()
    db.refresh(ticket)

    return {
        "status": True,
        "message": "Ticket created successfully",
        "data": ticket
    }


# =====================================
# GET ALL TICKETS
# =====================================
@router.get("/")
def get_tickets(
    db: Session = Depends(get_db)
):
    return db.query(Ticket).all()


# =====================================
# GET TICKET BY ID
# =====================================
@router.get("/{ticket_id}")
def get_ticket(
    ticket_id: int,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return ticket


# =====================================
# UPDATE TICKET
# =====================================
@router.put("/{ticket_id}")
def update_ticket(
    ticket_id: int,
    payload: TicketUpdate,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    for key, value in payload.model_dump().items():
        setattr(ticket, key, value)

    db.commit()
    db.refresh(ticket)

    return {
        "status": True,
        "message": "Ticket updated successfully",
        "data": ticket
    }


# =====================================
# ASSIGN TICKET
# =====================================
@router.put("/assign/{ticket_id}")
def assign_ticket(
    ticket_id: int,
    payload: TicketAssign,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    ticket.assigned_to = payload.assigned_to
    ticket.status = "Assigned"

    db.commit()
    db.refresh(ticket)

    return {
        "status": True,
        "message": "Ticket assigned successfully",
        "data": ticket
    }


# =====================================
# REASSIGN TICKET
# =====================================
@router.put("/reassign/{ticket_id}")
def reassign_ticket(
    ticket_id: int,
    payload: TicketReassign,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    ticket.assigned_to = payload.assigned_to

    db.commit()
    db.refresh(ticket)

    return {
        "status": True,
        "message": "Ticket reassigned successfully",
        "data": ticket
    }


# =====================================
# GET ASSIGNED TICKETS
# =====================================
@router.get("/assigned/{employee_id}")
def get_assigned_tickets(
    employee_id: int,
    db: Session = Depends(get_db)
):

    tickets = db.query(Ticket).filter(
        Ticket.assigned_to == employee_id
    ).all()

    return tickets


# =====================================
# START TICKET
# =====================================
@router.put("/start/{ticket_id}")
def start_ticket(
    ticket_id: int,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    ticket.status = "In Progress"

    db.commit()
    db.refresh(ticket)

    return {
        "status": True,
        "message": "Ticket started successfully",
        "ticket_status": ticket.status
    }


# =====================================
# RESOLVE TICKET
# =====================================
@router.put("/resolve/{ticket_id}")
def resolve_ticket(
    ticket_id: int,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    ticket.status = "Resolved"

    db.commit()
    db.refresh(ticket)

    return {
        "status": True,
        "message": "Ticket resolved successfully",
        "ticket_status": ticket.status
    }


# =====================================
# CLOSE TICKET
# =====================================
@router.put("/close/{ticket_id}")
def close_ticket(
    ticket_id: int,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    ticket.status = "Closed"

    db.commit()
    db.refresh(ticket)

    return {
        "status": True,
        "message": "Ticket closed successfully",
        "ticket_status": ticket.status
    }


# =====================================
# DELETE TICKET
# =====================================
@router.delete("/{ticket_id}")
def delete_ticket(
    ticket_id: int,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    db.delete(ticket)
    db.commit()

    return {
        "status": True,
        "message": "Ticket deleted successfully"
    }