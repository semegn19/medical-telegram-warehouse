from pathlib import Path
import json
import pandas as pd
from sqlalchemy import create_engine
import os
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

json_dir = Path("data/raw/telegram_messages")

dfs = []

for file in json_dir.rglob("*.json"):

    with open(file, encoding="utf-8") as f:
        data = json.load(f)

    dfs.append(pd.DataFrame(data))

df = pd.concat(dfs)

df.to_sql(
    "telegram_messages",
    engine,
    schema="raw",
    if_exists="replace",
    index=False
)

print("Loaded successfully.")