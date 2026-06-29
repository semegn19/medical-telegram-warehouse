from pathlib import Path
import pandas as pd
from ultralytics import YOLO
from tqdm import tqdm

####################################################
# Configuration
####################################################

IMAGE_ROOT = Path("data/raw/images")
OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_CSV = OUTPUT_DIR / "image_detections.csv"

MODEL_NAME = "yolov8n.pt"

####################################################
# Load YOLO Model
####################################################

print("Loading YOLO model...")

model = YOLO(MODEL_NAME)

print("Model loaded successfully.\n")

####################################################
# Objects considered as products
####################################################

PRODUCT_OBJECTS = {
    "bottle",
    "book",
    "cup",
    "cell phone",
    "vase",
    "refrigerator"
}

####################################################
# Collect Images
####################################################

image_files = []

for ext in ("*.jpg", "*.jpeg", "*.png"):

    image_files.extend(IMAGE_ROOT.rglob(ext))

print(f"Found {len(image_files)} images.\n")

####################################################
# Detection
####################################################

results_list = []

for image_path in tqdm(image_files, desc="Running YOLO"):

    try:

        channel_name = image_path.parent.name

        message_id = int(image_path.stem)

        results = model(str(image_path), verbose=False)

        detected_classes = set()

        image_category = "other"

        if len(results) > 0:

            result = results[0]

            for box in result.boxes:

                cls = int(box.cls[0])

                confidence = float(box.conf[0])

                class_name = model.names[cls]

                detected_classes.add(class_name)

                results_list.append({
                    "message_id": message_id,
                    "channel_name": channel_name,
                    "image_path": str(image_path),
                    "detected_class": class_name,
                    "confidence_score": round(confidence, 4),
                    "image_category": ""   # temporary
                })

        ####################################################
        # Determine Image Category
        ####################################################

        has_person = "person" in detected_classes

        has_product = any(
            obj in PRODUCT_OBJECTS
            for obj in detected_classes
        )

        if has_person and has_product:

            image_category = "promotional"

        elif has_product:

            image_category = "product_display"

        elif has_person:

            image_category = "lifestyle"

        else:

            image_category = "other"

        ####################################################
        # Update category for every detection
        ####################################################

        for row in results_list[::-1]:

            if (
                row["message_id"] == message_id
                and row["channel_name"] == channel_name
            ):

                if row["image_category"] == "":

                    row["image_category"] = image_category

                else:
                    break

        ####################################################
        # No detections
        ####################################################

        if len(detected_classes) == 0:

            results_list.append({

                "message_id": message_id,

                "channel_name": channel_name,

                "image_path": str(image_path),

                "detected_class": None,

                "confidence_score": None,

                "image_category": "other"

            })

    except Exception as e:

        print(f"\nError processing {image_path}")

        print(e)

####################################################
# Save CSV
####################################################

df = pd.DataFrame(results_list)

df.sort_values(
    ["channel_name", "message_id"],
    inplace=True
)

df.to_csv(
    OUTPUT_CSV,
    index=False
)

print("\nFinished!")

print(f"Detections saved to:\n{OUTPUT_CSV}")

print(f"\nTotal rows: {len(df)}")