from sqlalchemy import Column, Integer, String, Date
from app.core.database import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)

    project_name = Column(String(100))

    description = Column(String(255))

    start_date = Column(Date)

    end_date = Column(Date)

    status = Column(String(50))