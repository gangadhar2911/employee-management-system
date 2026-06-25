from sqlalchemy import Column, Integer, ForeignKey, Date, Float, String
from app.core.database import Base


class Timesheet(Base):
    __tablename__ = "timesheets"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        nullable=False
    )

    project_id = Column(
        Integer,
        ForeignKey("projects.id"),
        nullable=False
    )

    work_date = Column(Date, nullable=False)

    hours_worked = Column(Float, nullable=False)

    remarks = Column(String(500))