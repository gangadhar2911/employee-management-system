from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from jose import jwt, JWTError
from datetime import datetime, timedelta

from app.core.database import get_db
from app.models.user import User
from app.schemas.password import ForgotPassword, ResetPassword
from app.utils.security import hash_password

router = APIRouter(
    prefix="/password",
    tags=["Password Management"]
)

# =========================
# CONFIG
# =========================
SECRET_KEY = "your_secret_key"
ALGORITHM = "HS256"
RESET_TOKEN_EXPIRE_MINUTES = 15


# =========================
# CREATE RESET TOKEN
# =========================
def create_reset_token(email: str):

    expire = datetime.utcnow() + timedelta(
        minutes=RESET_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": email,
        "exp": expire,
        "type": "reset"
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


# =========================
# FORGOT PASSWORD API
# =========================
@router.post("/forgot")
def forgot_password(
    data: ForgotPassword,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    token = create_reset_token(user.email)

    # (In real project → send email here)
    return {
        "status": True,
        "message": "Password reset link generated",
        "reset_token": token
    }


# =========================
# RESET PASSWORD API
# =========================
@router.post("/reset")
def reset_password(
    data: ResetPassword,
    db: Session = Depends(get_db)
):

    try:
        payload = jwt.decode(
            data.token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        email = payload.get("sub")
        token_type = payload.get("type")

        if not email or token_type != "reset":
            raise HTTPException(
                status_code=400,
                detail="Invalid token"
            )

        user = db.query(User).filter(
            User.email == email
        ).first()

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        # update password
        user.password = hash_password(data.password)

        db.commit()
        db.refresh(user)

        return {
            "status": True,
            "message": "Password reset successful"
        }

    except JWTError:
        raise HTTPException(
            status_code=400,
            detail="Token expired or invalid"
        )