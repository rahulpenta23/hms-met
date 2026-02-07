from hmsproject.db.base import Base
from sqlalchemy import Column ,Integer,String ,DateTime
from sqlalchemy.sql  import func
class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key =True)
    paitent_name =  Column(String(100), nullable=False)
    doctor_name = Column(String(100), nullable=False)
    appointment_time = Column(DateTime, nullable=False)
    created_at = Column(DateTime, server_default=func.now())