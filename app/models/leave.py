from sqlalchemy import Column, Integer, String, Date, ForeignKey
from app.core.database import Base


class Leave(Base):
    __tablename__ = "leaves"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        nullable=False
    )

    leave_type = Column(String(100))
    start_date = Column(Date)
    end_date = Column(Date)
    reason = Column(String(500))

    status = Column(
        String(50),
        default="Pending"
    )