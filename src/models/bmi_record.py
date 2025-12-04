from sqlalchemy import Column, Integer, Float, String, DateTime
from datetime import datetime
from src.database import Base

class BmiRecord(Base):
    __tablename__ = "bmi_records"
    
    id = Column(Integer, primary_key=True, index=True)
    weight = Column(Float, nullable=False)
    height = Column(Float, nullable=False)
    bmi = Column(Float, nullable=False)
    category = Column(String(50), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
