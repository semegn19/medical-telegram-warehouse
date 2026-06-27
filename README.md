# Ethiopian Medical Business Data Warehouse

## Project Overview

This project builds an end-to-end ELT (Extract, Load, Transform) data pipeline for collecting, processing, and analyzing data from public Ethiopian medical and pharmaceutical Telegram channels.

The pipeline extracts messages and images from Telegram, stores them in a raw data lake, loads the raw data into a PostgreSQL database, and transforms it into a dimensional star schema using dbt. The resulting data warehouse supports analytical queries on product mentions, pricing trends, posting activity, and channel engagement.

This project was developed as part of a Data Engineering challenge focused on building a modern analytics platform.

---

## Project Objectives

- Scrape messages and images from public Telegram channels
- Store raw data in a structured data lake
- Load raw data into PostgreSQL
- Transform raw data using dbt
- Build a dimensional star schema for analytics
- Validate data quality with dbt tests
- Generate project documentation using dbt

---

## Project Structure

```
medical-telegram-warehouse/
│
├── data/
│   ├── raw/
│   │   ├── telegram_messages/
│   │   └── images/
│
├── logs/
│
├── src/
│   ├── scraper.py
│   ├── load_to_postgres.py
│   └── config.py
│
├── medical_warehouse/
│   ├── models/
│   │   ├── staging/
│   │   └── marts/
│   ├── tests/
│   ├── dbt_project.yml
│   └── ...
│
├── .env.example
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Technology Stack

- Python
- Telethon
- PostgreSQL
- dbt
- SQLAlchemy
- Pandas
- python-dotenv

---

## Data Pipeline

```
Telegram Channels
        │
        ▼
Telegram Scraper (Telethon)
        │
        ▼
Raw Data Lake (JSON + Images)
        │
        ▼
PostgreSQL (raw schema)
        │
        ▼
dbt Staging Models
        │
        ▼
Star Schema
(Dimensions + Fact Table)
        │
        ▼
Analytics
```

---

## Data Sources

The project uses publicly accessible Telegram channels related to Ethiopian medical and pharmaceutical businesses.

Example sources include:

- CheMed
- Lobelia Cosmetics
- Tikvah Pharma

The scraper extracts:

- Message ID
- Channel name
- Message date
- Message text
- View count
- Forward count
- Media information
- Downloaded images (when available)

---

## Database Schema

### Raw Layer

```
raw.telegram_messages
```

Contains the raw data exactly as collected from Telegram.

### Staging Layer

```
stg_telegram_messages
```

Performs:

- Type casting
- Column renaming
- Null filtering
- Message cleaning
- Feature engineering

### Mart Layer

Dimension Tables

- dim_channels
- dim_dates

Fact Table

- fct_messages

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/<your_username>/medical-telegram-warehouse.git

cd medical-telegram-warehouse
```

---

### 2. Create a Virtual Environment

Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create a file named

```
.env
```

using the provided

```
.env.example
```

template.

Example:

```env
# Telegram

API_ID=your_api_id
API_HASH=your_api_hash
PHONE=+2519XXXXXXXX

# PostgreSQL

DB_HOST=localhost
DB_PORT=5432
DB_NAME=medical_warehouse
DB_USER=postgres
DB_PASSWORD=your_password
```

---

### 5. Create the PostgreSQL Database

Example:

```sql
CREATE DATABASE medical_warehouse;
```

---

### 6. Run the Telegram Scraper

```bash
python src/scraper.py
```

This will:

- Download Telegram messages
- Download images
- Store raw JSON files
- Generate scraper logs

---

### 7. Load Data into PostgreSQL

```bash
python src/load_to_postgres.py
```

---

### 8. Run dbt

Navigate to the dbt project:

```bash
cd medical_warehouse
```

Run models:

```bash
dbt run
```

Run tests:

```bash
dbt test
```

Generate documentation:

```bash
dbt docs generate
```

Serve documentation locally:

```bash
dbt docs serve
```

---

## Data Quality Tests

The project includes:

Built-in dbt tests

- unique
- not_null
- relationships

Custom tests

- assert_no_future_messages
- assert_positive_views

These tests ensure that the warehouse contains valid and consistent data.

---

## Generated Documentation

dbt automatically generates interactive documentation including:

- Model lineage
- Column descriptions
- Data tests
- Dependencies
- Source information

Generate using:

```bash
dbt docs generate
```

View using:

```bash
dbt docs serve
```

---

## Environment Variables

| Variable | Description |
|-----------|-------------|
| API_ID | Telegram API ID |
| API_HASH | Telegram API Hash |
| PHONE | Telegram account phone number |
| DB_HOST | PostgreSQL server hostname |
| DB_PORT | PostgreSQL port |
| DB_NAME | PostgreSQL database name |
| DB_USER | PostgreSQL username |
| DB_PASSWORD | PostgreSQL password |

---
