from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.database import Base

class Designation(Base):
    __tablename__ = "designations"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    department_id = Column(
        Integer,
        ForeignKey("departments.id")
        
    )