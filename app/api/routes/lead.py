from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.client import Client
from app.models.lead import Lead

from app.schemas.lead import (
    LeadCreate,
    LeadUpdate,
    LeadAssign
)

router = APIRouter(
    prefix="/leads",
    tags=["Lead Management"]
)


# CREATE LEAD
@router.post("/")
def create_lead(
    payload: LeadCreate,
    db: Session = Depends(get_db)
):

    client = (
        db.query(Client)
        .filter(Client.id == payload.client_id)
        .first()
    )

    if not client:
        raise HTTPException(
            status_code=404,
            detail="Client not found"
        )

    lead = Lead(
        **payload.model_dump()
    )

    db.add(lead)
    db.commit()
    db.refresh(lead)

    return {
        "status": True,
        "message": "Lead created successfully",
        "data": lead
    }


# GET ALL LEADS
@router.get("/")
def get_leads(
    db: Session = Depends(get_db)
):
    return db.query(Lead).all()


# GET LEAD BY ID
@router.get("/{lead_id}")
def get_lead(
    lead_id: int,
    db: Session = Depends(get_db)
):

    lead = (
        db.query(Lead)
        .filter(Lead.id == lead_id)
        .first()
    )

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    return lead


# UPDATE LEAD
@router.put("/{lead_id}")
def update_lead(
    lead_id: int,
    payload: LeadUpdate,
    db: Session = Depends(get_db)
):

    lead = (
        db.query(Lead)
        .filter(Lead.id == lead_id)
        .first()
    )

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    for key, value in payload.model_dump().items():
        setattr(lead, key, value)

    db.commit()
    db.refresh(lead)

    return {
        "status": True,
        "message": "Lead updated successfully",
        "data": lead
    }


# ASSIGN LEAD
@router.put("/assign/{lead_id}")
def assign_lead(
    lead_id: int,
    payload: LeadAssign,
    db: Session = Depends(get_db)
):

    lead = (
        db.query(Lead)
        .filter(Lead.id == lead_id)
        .first()
    )

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    lead.assigned_to = payload.assigned_to

    db.commit()
    db.refresh(lead)

    return {
        "status": True,
        "message": "Lead assigned successfully",
        "assigned_to": payload.assigned_to
    }


# CONVERT LEAD
@router.put("/convert/{lead_id}")
def convert_lead(
    lead_id: int,
    db: Session = Depends(get_db)
):

    lead = (
        db.query(Lead)
        .filter(Lead.id == lead_id)
        .first()
    )

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    lead.status = "Converted"

    db.commit()
    db.refresh(lead)

    return {
        "status": True,
        "message": "Lead converted successfully"
    }


# DELETE LEAD
@router.delete("/{lead_id}")
def delete_lead(
    lead_id: int,
    db: Session = Depends(get_db)
):

    lead = (
        db.query(Lead)
        .filter(Lead.id == lead_id)
        .first()
    )

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    db.delete(lead)
    db.commit()

    return {
        "status": True,
        "message": "Lead deleted successfully"
    }
