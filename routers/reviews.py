from fastapi import APIRouter
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from services.reviews import ReviewService
from config.connection import db_con
from schemas.reviews import NewReviewRequest, NewReviewResponse
from schemas.hotels import ReviewList
from config.db import Base, engine
Base.metadata.create_all(bind=engine)

review_service = ReviewService()
reviews_router = APIRouter(prefix= "/reviews", tags= ["Reviews"])

@reviews_router.get("/", response_model=list[ReviewList])
def review_list(db: Session = Depends(db_con)):
    return review_service.get_reviews(db)

@reviews_router.post("/add-review")
def add_review(data: NewReviewRequest, db: Session = Depends(db_con)):
    return review_service.create_review(data, db)