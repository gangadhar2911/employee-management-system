from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.user import User
from app.models.role import Role

from app.schemas.user import UserCreate
from app.schemas.auth import LoginRequest

from app.utils.security import hash_password, verify_password
from app.utils.jwt import create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register")
def register(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        return {
            "status": False,
            "message": "Email already exists"
        }

    role = db.query(Role).filter(
        Role.id == user_data.role_id
    ).first()

    if not role:
        return {
            "status": False,
            "message": "Role not found"
        }

    new_user = User(
        full_name=user_data.full_name,
        email=user_data.email,
        password=hash_password(user_data.password),
        role_id=user_data.role_id
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "status": True,
        "message": "User Registered Successfully",
        "user": {
            "id": new_user.id,
            "full_name": new_user.full_name,
            "email": new_user.email
        }
    }


@router.post("/login")
def login(
    login_data: LoginRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.email == login_data.email
    ).first()

    if not user:
        return {
            "status": False,
            "message": "Invalid Email"
        }

    if not verify_password(
        login_data.password,
        user.password
    ):
        return {
            "status": False,
            "message": "Invalid Password"
        }

    access_token = create_access_token(
        {
            "sub": user.email,
            "user_id": user.id,
            "role_id": user.role_id
        }
    )

    return {
        "status": True,
        "message": "Login Successful",
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email,
            "role_id": user.role_id
        }
    }