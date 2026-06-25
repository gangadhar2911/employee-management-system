from fastapi import APIRouter

router = APIRouter(
    prefix="/password",
    tags=["Password"]
)

@router.post("/forgot")
def forgot_password():
    return {"message": "Reset Link Sent"}

@router.post("/reset")
def reset_password():
    return {"message": "Password Reset Successfully"}