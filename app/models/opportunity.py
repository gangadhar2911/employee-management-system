from sqlalchemy import Column,Integer,String
from app.core.database import Base

class Opportunity(Base):
    __tablename__="opportunities"

    id=Column(Integer,primary_key=True)
    lead_id=Column(Integer)
    status=Column(String(50))