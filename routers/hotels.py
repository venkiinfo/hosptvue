from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from services.hotels import HotelService
from schemas.hotels import NewHotelRequest, NewHotelResponse, HotelList, HotelUpdateRequest
from config.connection import db_con
from config.db import Base, engine
Base.metadata.create_all(bind=engine)

hotelService = HotelService()

hotel_router = APIRouter(prefix= "/hotels", tags= ["Hotels"])

@hotel_router.get("/", response_model=list[HotelList])
def hotel_list(db:Session= Depends(db_con)):
    return hotelService.get_hotels(db)

@hotel_router.post("/add-hotel", response_model=NewHotelResponse)
def create_hotel(data: NewHotelRequest, db: Session = Depends(db_con)):
    return hotelService.create_hotel(data, db)

@hotel_router.delete("/delete-hotel/{hotel_id}")
def create_hotel(hotelid, db: Session = Depends(db_con)):
    return hotelService.delete_hotel(hotelid, db)

@hotel_router.post("/update-hotel", response_model=NewHotelResponse)
def create_hotel(data: HotelUpdateRequest, db: Session = Depends(db_con)):
    return hotelService.update_hotel(data, db)