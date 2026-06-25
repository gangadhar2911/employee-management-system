from fastapi import APIRouter

from app.services.email_service import send_email

router = APIRouter(
    prefix="/notifications",
    tags=["Notifications"]
)


@router.post("/send")
def send_notification():

    return send_email(
        email="test@gmail.com",
        subject="Test Notification",
        message="Notification sent successfully"
    )