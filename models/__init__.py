import os

from pymongo import MongoClient
from dotenv import load_dotenv
import certifi


load_dotenv()


MONGO_URI = os.getenv("MONGO_URI")


client = MongoClient(
    MONGO_URI,
    tlsCAFile=certifi.where()
)


db = client["ecommerce"]


users_collection = db["users"]
products_collection = db["products"]
carts_collection = db["carts"]
orders_collection = db["orders"]