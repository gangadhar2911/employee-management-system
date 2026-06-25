from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.services.email_service import send_mail
from app.core.database import get_db
from app.models.notification import Notification
from app.schemas.notification import NotificationCreate

router = APIRouter(
    prefix="/notifications",
    tags=["Notifications"]
)

# =========================
# CREATE NOTIFICATION
# =========================
@router.post("/")
def create_notification(
    notification: NotificationCreate,
    db: Session = Depends(get_db)
):

    new_notification = Notification(
        title=notification.title,
        message=notification.message,
        status="Unread"
    )

    db.add(new_notification)
    db.commit()
    db.refresh(new_notification)

    return {
        "status": True,
        "message": "Notification created successfully",
        "data": {
            "id": new_notification.id,
            "title": new_notification.title,
            "message": new_notification.message,
            "status": new_notification.status
        }
    }


# =========================
# GET ALL NOTIFICATIONS
# =========================
@router.get("/")
def get_notifications(db: Session = Depends(get_db)):

    notifications = db.query(Notification).all()

    return {
        "status": True,
        "count": len(notifications),
        "data": [
            {
                "id": n.id,
                "title": n.title,
                "message": n.message,
                "status": n.status
            }
            for n in notifications
        ]
    }