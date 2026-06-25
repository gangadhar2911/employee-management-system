from fastapi import Depends, HTTPException
from app.utils.jwt import get_current_user


def admin_required(
    current_user=Depends(get_current_user)
):

    if current_user.get("role") != "admin":

        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )

    return current_user


def manager_required(
    current_user=Depends(get_current_user)
):

    if current_user.get("role") not in [
        "admin",
        "manager"
    ]:

        raise HTTPException(
            status_code=403,
            detail="Manager access required"
        )

    return current_user