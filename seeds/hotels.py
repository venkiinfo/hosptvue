import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.db import session_local, engine, Base
from models.hotels import Hotels

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

db = session_local()

hotels = [
    {
        "unique_hotel_id": "HOTEL001",
        "name": "Marina Grand Hotel",
        "location": "Chennai"
    },
    {
        "unique_hotel_id": "HOTEL002",
        "name": "Bayview Residency",
        "location": "Chennai"
    },
    {
        "unique_hotel_id": "HOTEL003",
        "name": "Coromandel Suites",
        "location": "Chennai"
    },
    {
        "unique_hotel_id": "HOTEL004",
        "name": "ECR Beach Resort",
        "location": "Chennai"
    },
    {
        "unique_hotel_id": "HOTEL005",
        "name": "Velachery Business Inn",
        "location": "Chennai"
    },
    {
        "unique_hotel_id": "HOTEL006",
        "name": "TechPark Suites",
        "location": "Bangalore"
    },
    {
        "unique_hotel_id": "HOTEL007",
        "name": "Garden City Grand",
        "location": "Bangalore"
    },
    {
        "unique_hotel_id": "HOTEL008",
        "name": "Whitefield Executive Stay",
        "location": "Bangalore"
    },
    {
        "unique_hotel_id": "HOTEL009",
        "name": "Electronic City Inn",
        "location": "Bangalore"
    },
    {
        "unique_hotel_id": "HOTEL010",
        "name": "Silicon Residency",
        "location": "Bangalore"
    },
    {
        "unique_hotel_id": "HOTEL011",
        "name": "Charminar Crown",
        "location": "Hyderabad"
    },
    {
        "unique_hotel_id": "HOTEL012",
        "name": "Cyber Towers Residency",
        "location": "Hyderabad"
    },
    {
        "unique_hotel_id": "HOTEL013",
        "name": "Pearl City Suites",
        "location": "Hyderabad"
    },
    {
        "unique_hotel_id": "HOTEL014",
        "name": "Golconda Elite",
        "location": "Hyderabad"
    },
    {
        "unique_hotel_id": "HOTEL015",
        "name": "Hitech Business Hotel",
        "location": "Hyderabad"
    },
    {
        "unique_hotel_id": "HOTEL016",
        "name": "Arabian Sea Grand",
        "location": "Mumbai"
    },
    {
        "unique_hotel_id": "HOTEL017",
        "name": "Marine Drive Residency",
        "location": "Mumbai"
    },
    {
        "unique_hotel_id": "HOTEL018",
        "name": "Gateway Executive Suites",
        "location": "Mumbai"
    },
    {
        "unique_hotel_id": "HOTEL019",
        "name": "Bandra Heights",
        "location": "Mumbai"
    },
    {
        "unique_hotel_id": "HOTEL020",
        "name": "Andheri Business Inn",
        "location": "Mumbai"
    },
    {
        "unique_hotel_id": "HOTEL021",
        "name": "Capital Crown",
        "location": "Delhi"
    },
    {
        "unique_hotel_id": "HOTEL022",
        "name": "Connaught Residency",
        "location": "Delhi"
    },
    {
        "unique_hotel_id": "HOTEL023",
        "name": "Imperial Plaza",
        "location": "Delhi"
    },
    {
        "unique_hotel_id": "HOTEL024",
        "name": "AeroCity Grand",
        "location": "Delhi"
    },
    {
        "unique_hotel_id": "HOTEL025",
        "name": "India Gate Executive Stay",
        "location": "Delhi"
    }
]

for hotel_data in hotels:

    exists = (
        db.query(Hotels)
        .filter(
            Hotels.unique_hotel_id ==
            hotel_data["unique_hotel_id"]
        )
        .first()
    )

    if not exists:
        hotel = Hotels(**hotel_data)
        db.add(hotel)

db.commit()

print(f"{len(hotels)} hotels seeded successfully.")