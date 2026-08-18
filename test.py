import os
import certifi
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

uri = os.getenv("MONGO_URI")

print("URI loaded:", bool(uri))

try:
    client = MongoClient(
        uri,
        tlsCAFile=certifi.where(),
        serverSelectionTimeoutMS=10000
    )

    result = client.admin.command("ping")

    print("MongoDB connection successful!")
    print(result)

except Exception as e:
    print("MongoDB connection FAILED!")
    print(type(e).__name__)
    print(e)