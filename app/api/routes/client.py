from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.client import Client

from app.schemas.client import (
    ClientCreate,
    ClientUpdate,
    ClientResponse
)

router = APIRouter(
    prefix="/clients",
    tags=["Clients"]
)


@router.post("/", response_model=ClientResponse)
def create_client(
    payload: ClientCreate,
    db: Session = Depends(get_db)
):

    existing = (
        db.query(Client)
        .filter(Client.email == payload.email)
        .first()
    )

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Client already exists"
        )

    client = Client(
        **payload.model_dump()
    )

    db.add(client)
    db.commit()
    db.refresh(client)

    return client


@router.get("/")
def get_clients(
    db: Session = Depends(get_db)
):
    return db.query(Client).all()


@router.get("/{client_id}")
def get_client(
    client_id: int,
    db: Session = Depends(get_db)
):

    client = (
        db.query(Client)
        .filter(Client.id == client_id)
        .first()
    )

    if not client:
        raise HTTPException(
            status_code=404,
            detail="Client not found"
        )

    return client


@router.put("/{client_id}")
def update_client(
    client_id: int,
    payload: ClientUpdate,
    db: Session = Depends(get_db)
):

    client = (
        db.query(Client)
        .filter(Client.id == client_id)
        .first()
    )

    if not client:
        raise HTTPException(
            status_code=404,
            detail="Client not found"
        )

    for key, value in payload.model_dump().items():
        setattr(client, key, value)

    db.commit()
    db.refresh(client)

    return client


@router.delete("/{client_id}")
def delete_client(
    client_id: int,
    db: Session = Depends(get_db)
):

    client = (
        db.query(Client)
        .filter(Client.id == client_id)
        .first()
    )

    if not client:
        raise HTTPException(
            status_code=404,
            detail="Client not found"
        )

    db.delete(client)
    db.commit()

    return {
        "status": True,
        "message": "Client deleted successfully"
    }