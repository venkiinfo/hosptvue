from repositories.hotels import HotelRepository
from sqlalchemy.orm import Session
import uuid

class HotelService():

    def __init__(self):
        self.repo = HotelRepository()

    def get_hotels(self, db:Session):
        return self.repo.list_hotel(db)
    
    def create_hotel(self, hotel_data, db:Session):
        hotel_name_prefix = hotel_data.name[:3]
        hotel_id = hotel_name_prefix.upper() + str(uuid.uuid4()).replace("-", "")[:6].upper()
        hotel_data.unique_hotel_id = hotel_id
        return self.repo.add_hotel(hotel_data, db)
    
    def delete_hotel(self, hotelid, db):
        return self.repo.remove_hotel(db, hotelid)
    
    def update_hotel(self, hotel_data, db:Session):
        return self.repo.update_hotel(hotel_data, db)
    