# app/models/ticket_assignment.py

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import ForeignKey

from app.core.database import Base


class TicketAssignment(Base):
    __tablename__ = "ticket_assignments"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    ticket_id = Column(
        Integer,
        ForeignKey("tickets.id")
    )

    employee_id = Column(
        Integer,
        ForeignKey("employees.id")
    )