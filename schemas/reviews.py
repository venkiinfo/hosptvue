from pydantic import BaseModel
from enums.review_category import ReviewCategory

class NewReviewRequest(BaseModel):
    review : str
    hotel_id : int
    rating : float
    category : ReviewCategory

class ReviewList(BaseModel):
    id : int
    review : str
    category : ReviewCategory
    status : bool

class ReviewUpdateRequest(BaseModel):
    id: int
    review : str
    category : ReviewCategory
    status : bool = True 

class NewReviewResponse(NewReviewRequest):
    id : int
    class Config():
        from_attributes = True