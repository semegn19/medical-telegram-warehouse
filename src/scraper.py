import json
import logging
import traceback
from pathlib import Path
from datetime import datetime

from telethon.sync import TelegramClient
from telethon.tl.types import MessageMediaPhoto

from config import API_ID, API_HASH, PHONE

####################################################
# Logging
####################################################

Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    filename="logs/scraper.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

####################################################
# Directories
####################################################

RAW_DATA_DIR = Path("data/raw/telegram_messages")
IMAGE_DIR = Path("data/raw/images")

RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
IMAGE_DIR.mkdir(parents=True, exist_ok=True)

####################################################
# Telegram Channels
####################################################

CHANNELS = [
    # "CheMed123",
    "lobelia4cosmetics",
    "tikvahpharma"
]

MAX_MESSAGES = 1000

####################################################
# Client
####################################################

print("Connecting to Telegram...")

client = TelegramClient(
    "telegram_session",
    API_ID,
    API_HASH
)

client.start(phone=PHONE)

print("Successfully connected to Telegram!\n")

####################################################
# Scraper
####################################################

for channel in CHANNELS:

    try:

        print("=" * 60)
        print(f"Scraping channel: {channel}")

        logging.info(f"Scraping {channel}")

        # Verify channel exists
        entity = client.get_entity(channel)

        messages = []

        channel_folder = IMAGE_DIR / channel
        channel_folder.mkdir(parents=True, exist_ok=True)

        count = 0

        for message in client.iter_messages(entity, limit=MAX_MESSAGES):

            count += 1

            print(
                f"\rProcessed {count}/{MAX_MESSAGES} messages...",
                end="",
                flush=True
            )

            image_path = None

            if isinstance(message.media, MessageMediaPhoto):

                image_path = channel_folder / f"{message.id}.jpg"

                client.download_media(
                    message,
                    file=image_path
                )

            record = {
                "message_id": message.id,
                "channel_name": channel,
                "message_date": message.date.isoformat() if message.date else None,
                "message_text": message.message,
                "has_media": message.media is not None,
                "image_path": str(image_path) if image_path else None,
                "views": message.views,
                "forwards": message.forwards
            }

            messages.append(record)

        print(f"\nFinished scraping {count} messages.")

        ################################################
        # Save JSON
        ################################################

        today = datetime.today().strftime("%Y-%m-%d")

        save_dir = RAW_DATA_DIR / today
        save_dir.mkdir(parents=True, exist_ok=True)

        output = save_dir / f"{channel}.json"

        print(f"Saving JSON to {output}")

        with open(output, "w", encoding="utf-8") as f:
            json.dump(
                messages,
                f,
                indent=4,
                ensure_ascii=False
            )

        print("JSON saved successfully.")

        logging.info(
            f"{channel}: {len(messages)} messages scraped."
        )

    except Exception as e:

        print(f"\nError while scraping {channel}")
        print(e)
        traceback.print_exc()

        logging.error(f"{channel}: {str(e)}")
        logging.error(traceback.format_exc())

print("\nDisconnecting from Telegram...")
client.disconnect()
print("Done!")