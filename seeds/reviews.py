import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import random
from datetime import datetime

from config.db import session_local, engine, Base
from models.reviews import Reviews
from models.hotels import Hotels

db = session_local()

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

categories = [
    "Food",
    "Room",
    "Service",
    "WiFi",
    "Location",
    "Price",
    "Cleanliness",
    "Amenities"
]

positive_reviews = [
    "Excellent service and friendly staff",
    "Room was very clean and comfortable",
    "Amazing food and great ambience",
    "Fast WiFi and smooth check-in process",
    "Perfect location near tourist attractions",
    "Great value for money",
    "Very clean property and well maintained",
    "Amenities exceeded expectations"
]

negative_reviews = [
    "Room was dirty and poorly maintained",
    "Food quality was disappointing",
    "Staff was unhelpful and rude",
    "WiFi connection kept disconnecting",
    "Location was difficult to access",
    "Price was too high for the experience",
    "Bathrooms were not clean",
    "Amenities were outdated"
]

neutral_reviews = [
    "Average experience overall",
    "Food was okay",
    "Room was acceptable",
    "Service was decent",
    "WiFi worked most of the time",
    "Location was convenient",
    "Price was reasonable",
    "Amenities were satisfactory"
]

hotel_ids = [hotel.id for hotel in db.query(Hotels.id).all()]

batch = []

for _ in range(10000):

    sentiment = random.choice(
        ["positive", "negative", "neutral"]
    )

    if sentiment == "positive":
        review_text = random.choice(positive_reviews)
        rating = round(random.uniform(4.0, 5.0), 1)

    elif sentiment == "negative":
        review_text = random.choice(negative_reviews)
        rating = round(random.uniform(1.0, 2.5), 1)

    else:
        review_text = random.choice(neutral_reviews)
        rating = round(random.uniform(2.5, 4.0), 1)

    review = Reviews(
        review=review_text,
        hotel_id=random.choice(hotel_ids),
        rating=rating,
        category=random.choice(categories),
        status=True,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )

    batch.append(review)

db.bulk_save_objects(batch)
db.commit()

print("10000 reviews inserted successfully")