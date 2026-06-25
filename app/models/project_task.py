from sqlalchemy import Column, Integer, String, ForeignKey, Date
from app.core.database import Base


class ProjectTask(Base):
    __tablename__ = "project_tasks"

    id = Column(Integer, primary_key=True, index=True)

    project_id = Column(
        Integer,
        ForeignKey("projects.id"),
        nullable=False
    )

    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        nullable=False
    )

    title = Column(String(255), nullable=False)

    description = Column(String(500))

    priority = Column(
        String(50),
        default="Medium"
    )

    status = Column(
        String(50),
        default="Pending"
    )

    deadline = Column(Date)