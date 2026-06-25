from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.permission import Permission
from app.schemas.permission import (
    PermissionCreate,
    PermissionResponse
)

router = APIRouter(
    prefix="/permissions",
    tags=["Permissions"]
)


@router.post("/", response_model=PermissionResponse)
def create_permission(
    payload: PermissionCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(Permission).filter(
        Permission.name == payload.name
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Permission already exists"
        )

    permission = Permission(
        name=payload.name,
        description=payload.description
    )

    db.add(permission)
    db.commit()
    db.refresh(permission)

    return permission


@router.get("/", response_model=list[PermissionResponse])
def get_permissions(
    db: Session = Depends(get_db)
):
    return db.query(Permission).all()