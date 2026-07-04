from fastapi import FastAPI
from config.connection import db_con
from routers.index import hotel_router, reviews_router

app = FastAPI()

# DB Connection
db_con()

# Include routers
app.include_router(hotel_router)
app.include_router(reviews_router)