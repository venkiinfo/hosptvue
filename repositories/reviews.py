from models.reviews import Reviews
from sqlalchemy.orm import Session, joinedload


class ReviewRepository():

    def __init__(self):
        pass 

    def list_review(self, db: Session):
        return db.query(Reviews).options(joinedload(Reviews.hotel)).all()

    def add_review(self, new_review, db: Session):
        review = Reviews(**new_review.dict())
        db.add(review)
        db.commit()
        db.refresh(review)
        return review
    
    def remove_review(self, db: Session, reviewid):
        try:
            review =  db.query(Reviews).filter(Reviews.id == reviewid).first()
            if not review:
                {"message":"review not found"}
            db.delete(review)
            db.commit()
            return {"message":"review deleted successfully"}
        except:
            return {"message":"review not found"}

    def update_review(self, review_data, db: Session):
        review_id = review_data.id
        review = db.query(Reviews).filter(Reviews.id == review_id).first()
        review.name = review_data.name
        review.status = review_data.status
        db.commit()
        db.refresh(review)
        return review
