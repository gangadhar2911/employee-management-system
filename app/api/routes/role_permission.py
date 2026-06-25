from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.role import Role
from app.models.permission import Permission
from app.models.role_permission import RolePermission

router = APIRouter(
    prefix="/role-permissions",
    tags=["Role Permissions"]
)


@router.post("/{role_id}/{permission_id}")
def assign_permission(
    role_id: int,
    permission_id: int,
    db: Session = Depends(get_db)
):

    role = db.query(Role).filter(Role.id == role_id).first()

    if not role:
        raise HTTPException(
            status_code=404,
            detail="Role not found"
        )

    permission = (
        db.query(Permission)
        .filter(Permission.id == permission_id)
        .first()
    )

    if not permission:
        raise HTTPException(
            status_code=404,
            detail="Permission not found"
        )

    exists = (
        db.query(RolePermission)
        .filter(
            RolePermission.role_id == role_id,
            RolePermission.permission_id == permission_id
        )
        .first()
    )

    if exists:
        raise HTTPException(
            status_code=400,
            detail="Permission already assigned"
        )

    mapping = RolePermission(
        role_id=role_id,
        permission_id=permission_id
    )

    db.add(mapping)
    db.commit()

    return {
        "message": "Permission assigned successfully"
    }