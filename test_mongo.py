import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

# MongoDB Configuration
MONGODB_URI = os.getenv('MONGODB_URI')

try:
    print(f"Connecting to MongoDB with tlsAllowInvalidCertificates=True...")
    client = MongoClient(
        MONGODB_URI,
        tlsAllowInvalidCertificates=True
    )
    client.admin.command('ping')
    print("Successfully connected to MongoDB!")
except Exception as e:
    print(f"Failed to connect: {e}")
finally:
    if 'client' in locals():
        client.close()
