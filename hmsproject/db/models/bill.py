from hmsproject.db.base import Base
from sqlalchemy import Column ,Integer,String ,DateTime,ForeignKey,Numeric
from sqlalchemy.sql  import func
class Bill(Base):
    __tablename__ = "bills"

    id = Column(Integer, primary_key =True)
    appointment_id =  Column(Integer, ForeignKey("appointments.id"), nullable=False)
    amount = Column(Numeric, nullable=False)
    status = Column(String(20), default="PENDING")
    created_at = Column(DateTime, server_default=func.now())