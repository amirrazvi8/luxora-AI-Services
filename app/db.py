from pymongo import MongoClient
from app.config import settings

client = MongoClient(settings.MONGODB_URI)
db = client["ecommerce"]


def get_collection(name: str):
    return db[name]
