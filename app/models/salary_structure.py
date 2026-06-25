from sqlalchemy import Column, Integer, Float, ForeignKey
from app.core.database import Base


class SalaryStructure(Base):
    __tablename__ = "salary_structures"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        nullable=False
    )

    basic_salary = Column(Float, nullable=False)
    hra = Column(Float, default=0)
    allowance = Column(Float, default=0)
    bonus = Column(Float, default=0)
    tax = Column(Float, default=0)
    pf = Column(Float, default=0)