# app/models/notification.py

from sqlalchemy import Column, Integer, String
from app.core.database import Base


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(100))

    message = Column(String(255))

    status = Column(String(20), default="Unread")