from enum import Enum

class ReviewCategory(str, Enum):
    FOOD = "Food"
    ROOM = "Room"
    SERVICE = "Service"
    WIFI = "WiFi"
    LOCATION = "Location"
    PRICE = "Price"
    CLEANLINESS = "Cleanliness"
    AMENITIES = "Amenities"