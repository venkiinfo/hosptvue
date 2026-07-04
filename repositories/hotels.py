from models.hotels import Hotels
from sqlalchemy.orm import Session


class HotelRepository():

    def __init__(self):
        pass 

    def list_hotel(self, db: Session):
        return db.query(Hotels).all()

    def add_hotel(self, new_hotel, db: Session):
        hotel = Hotels(**new_hotel.dict())
        db.add(hotel)
        db.commit()
        db.refresh(hotel)
        return hotel
    
    def remove_hotel(self, db: Session, hotelid):
        try:
            hotel =  db.query(Hotels).filter(Hotels.id == hotelid).first()
            if not hotel:
                {"message":"hotel not found"}
            db.delete(hotel)
            db.commit()
            return {"message":"hotel deleted successfully"}
        except:
            return {"message":"hotel not found"}

    def update_hotel(self, hotel_data, db: Session):
        hotel_id = hotel_data.id
        hotel = db.query(Hotels).filter(Hotels.id == hotel_id).first()
        hotel.name = hotel_data.name
        hotel.status = hotel_data.status
        db.commit()
        db.refresh(hotel)
        return hotel
