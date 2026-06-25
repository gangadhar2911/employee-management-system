from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.permission_service import has_permission
from app.core.security import get_current_user


def require_permission(permission_name: str):

    def permission_checker(
        db: Session = Depends(get_db),
        current_user=Depends(get_current_user)
    ):

        allowed = has_permission(
            db=db,
            role_id=current_user.role_id,
            permission_name=permission_name
        )

        if not allowed:
            raise HTTPException(
                status_code=403,
                detail="Permission denied"
            )

        return current_user

    return permission_checker