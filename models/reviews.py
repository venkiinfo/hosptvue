from sqlalchemy import Column, Integer, String, Boolean, Float,  DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from config.db import Base 

class Reviews(Base):
    
    __tablename__ = "reviews"

    id = Column(Integer, primary_key= True, index= True)
    review = Column(String)
    hotel_id = Column(Integer, ForeignKey("hotels.id", ondelete="CASCADE"), nullable= False)
    rating = Column(Float)
    category = Column(String)
    status = Column(Boolean, default= True)
    created_at = Column(DateTime, default= datetime.utcnow)
    updated_at = Column(DateTime, default= datetime.utcnow, onupdate= datetime.utcnow)
    hotel = relationship("Hotels",back_populates="reviews")
