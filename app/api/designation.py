
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.designation import Designation
from app.schemas.designation import DesignationCreate

router = APIRouter(
    prefix="/designations",
    tags=["Designations"]
)

@router.post("/")
def create_designation(
    request: DesignationCreate,
    db: Session = Depends(get_db)
):
    designation = Designation(
        name=request.name,
        department_id=request.department_id
    )

    db.add(designation)
    db.commit()
    db.refresh(designation)

    return designation


@router.get("/")
def get_designations(
    db: Session = Depends(get_db)
):
    return db.query(Designation).all()