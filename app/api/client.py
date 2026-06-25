from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.client import Client
from app.schemas.client import ClientCreate

router = APIRouter(
    prefix="/clients",
    tags=["Clients"]
)


@router.post("/")
def create_client(
    client: ClientCreate,
    db: Session = Depends(get_db)
):

    new_client = Client(**client.dict())

    db.add(new_client)
    db.commit()
    db.refresh(new_client)

    return new_client


@router.get("/")
def get_clients(
    db: Session = Depends(get_db)
):
    return db.query(Client).all()