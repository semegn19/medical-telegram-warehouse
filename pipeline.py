from dagster import (
    op,
    job,
    ScheduleDefinition,
    Failure,
)

import subprocess
import sys


#############################################
# Helper
#############################################

def run_script(script_path):

    result = subprocess.run(
        [sys.executable, script_path],
        capture_output=True,
        text=True
    )

    print(result.stdout)

    if result.returncode != 0:
        print(result.stderr)
        raise Failure(
            description=f"{script_path} failed."
        )


#############################################
# OP 1
#############################################

@op(
    description="Scrape Telegram channels."
)
def scrape_telegram_data():

    run_script("src/scraper.py")


#############################################
# OP 2
#############################################

@op(
    description="Load raw JSON into PostgreSQL."
)
def load_raw_to_postgres():

    run_script("src/load_to_postgres.py")


#############################################
# OP 3
#############################################

@op(
    description="Run dbt transformations."
)
def run_dbt_transformations():

    result = subprocess.run(
        ["dbt", "run"],
        cwd="medical_warehouse",
        capture_output=True,
        text=True
    )

    print(result.stdout)

    if result.returncode != 0:

        print(result.stderr)

        raise Failure(
            description="dbt run failed."
        )


#############################################
# OP 4
#############################################

@op(
    description="Run YOLO detection."
)
def run_yolo_enrichment():

    run_script("src/yolo_detect.py")


#############################################
# OP 5
#############################################

@op(
    description="Load YOLO detections into PostgreSQL."
)
def load_image_detections():

    run_script("src/load_detections.py")


#############################################
# JOB
#############################################

@job
def medical_pipeline():

    scrape_telegram_data()

    load_raw_to_postgres()

    run_dbt_transformations()

    run_yolo_enrichment()

    load_image_detections()


#############################################
# DAILY SCHEDULE
#############################################

daily_schedule = ScheduleDefinition(

    job=medical_pipeline,

    cron_schedule="0 0 * * *"

)