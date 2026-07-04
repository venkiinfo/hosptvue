from repositories.reviews import ReviewRepository
from sqlalchemy.orm import Session

class ReviewService():

    def __init__(self):
        self.repo = ReviewRepository()

    def get_reviews(self, db:Session):
        return self.repo.list_review(db)
    
    def create_review(self, review_data, db:Session):
        return self.repo.add_review(review_data, db)
    
    def delete_review(self, reviewid, db):
        return self.repo.remove_review(db, reviewid)
    
    def update_review(self, review_data, db:Session):
        return self.repo.update_review(review_data, db)
    