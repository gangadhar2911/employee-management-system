from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Date,
    ForeignKey
)
from sqlalchemy import Boolean
from app.core.database import Base


class Employee(Base):
    __tablename__ = "employees"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    employee_code = Column(
        String(50),
        unique=True
    )

    name = Column(String(100))

    email = Column(
        String(100),
        unique=True
    )

    phone = Column(String(20))

    department_id = Column(
        Integer,
        ForeignKey("departments.id")
    )

    designation_id = Column(
        Integer,
        ForeignKey("designations.id")
    )

    salary = Column(Float)

    joining_date = Column(Date)

    is_deleted = Column(
    Boolean,
    default=False
    )