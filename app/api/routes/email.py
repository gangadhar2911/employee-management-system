from fastapi import APIRouter

from app.services.email_service import send_email

router = APIRouter(
    prefix="/email",
    tags=["Email"]
)


@router.post("/send")
def send_test_email():

    return send_email(
        email="test@gmail.com",
        subject="Test Email",
        message="Email Service Working"
    )