import os
from dotenv import load_dotenv

load_dotenv()

API_ID = os.getenv("API_ID")
API_HASH = os.getenv("API_HASH")
PHONE = os.getenv("PHONE")

if not API_ID:
    raise ValueError("API_ID is missing from .env")

try:
    API_ID = int(API_ID)
except ValueError:
    raise ValueError("API_ID must be an integer.")

if not API_HASH:
    raise ValueError("API_HASH is missing from .env")

if not PHONE:
    raise ValueError("PHONE is missing from .env")