from pydantic import BaseModel

class NewHotelRequest(BaseModel):
    name : str
    location : str
    unique_hotel_id : str

class HotelList(BaseModel):
    id : int
    name : str
    unique_hotel_id : str
    status : bool

class HotelUpdateRequest(BaseModel):
    id: int
    name : str
    status : bool = True 

class ReviewList(BaseModel):
    id: int
    review: str
    status: bool
    hotel: HotelList

class NewHotelResponse(NewHotelRequest):
    id : int
    class Config():
        from_attributes = True