import os

import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = (
    f"postgresql://{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)

engine = create_engine(DATABASE_URL)

CSV_PATH = "data/processed/image_detections.csv"

print("Reading CSV...")

df = pd.read_csv(CSV_PATH)

print(f"Loaded {len(df)} detection records.")

print("Writing to PostgreSQL...")

df.to_sql(
    "image_detections",
    engine,
    schema="raw",
    if_exists="replace",
    index=False
)

print("Done!")