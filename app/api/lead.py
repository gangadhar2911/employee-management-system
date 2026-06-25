from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.lead import Lead
from app.schemas.lead import LeadCreate

router = APIRouter(
    prefix="/leads",
    tags=["Leads"]
)


@router.post("/")
def create_lead(
    lead: LeadCreate,
    db: Session = Depends(get_db)
):

    new_lead = Lead(**lead.dict())

    db.add(new_lead)
    db.commit()
    db.refresh(new_lead)

    return new_lead


@router.get("/")
def get_leads(
    db: Session = Depends(get_db)
):
    return db.query(Lead).all()