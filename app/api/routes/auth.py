from datetime import timedelta

from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

from app.core.rate_limiter import limiter

from app.models.user import User

from app.schemas.user import (
    UserCreate,
    UserLogin
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# ==================================
# REGISTER
# ==================================
@router.post("/register")
@limiter.limit("10/minute")
def register(
    request: Request,
    user: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    new_user = User(
        full_name=user.full_name,
        email=user.email,
        password=hash_password(user.password),
        role_id=user.role_id
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "status": True,
        "message": "User registered successfully"
    }


# ==================================
# LOGIN
# ==================================
@router.post("/login")
@limiter.limit("5/minute")
def login(
    request: Request,
    user: UserLogin,
    db: Session = Depends(get_db)
):

    db_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not verify_password(
        user.password,
        db_user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        data={"sub": db_user.email},
        expires_delta=timedelta(minutes=30)
    )

    return {
        "status": True,
        "access_token": access_token,
        "token_type": "bearer"
    }


# ==================================
# REFRESH TOKEN
# ==================================
@router.post("/refresh-token")
def refresh_token():

    return {
        "status": True,
        "message": "Refresh token endpoint"
    }


# ==================================
# FORGOT PASSWORD
# ==================================
@router.post("/forgot-password")
@limiter.limit("3/minute")
def forgot_password(
    request: Request,
    email: str
):

    return {
        "status": True,
        "message": f"Reset link sent to {email}"
    }


# ==================================
# RESET PASSWORD
# ==================================
@router.post("/reset-password")
def reset_password(
    email: str,
    new_password: str,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.password = hash_password(
        new_password
    )

    db.commit()

    return {
        "status": True,
        "message": "Password reset successfully"
    }