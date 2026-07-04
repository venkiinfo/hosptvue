from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from config.db import Base 
from models.reviews import Reviews

class Hotels(Base):
    
    __tablename__ = "hotels"

    id = Column(Integer, primary_key= True, index= True)
    unique_hotel_id = Column(String)
    name = Column(String)
    location = Column(String)
    status = Column(Boolean, default= True)
    created_at = Column(DateTime, default= datetime.utcnow)
    updated_at = Column(DateTime, default= datetime.utcnow, onupdate= datetime.utcnow)
    reviews = relationship("Reviews",back_populates="hotel",cascade="all, delete-orphan")
