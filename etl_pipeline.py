import logging
import os
import pandas as pd
import requests
from dotenv import load_dotenv
from sqlalchemy import create_engine

# 1. Logging setup (pipeline.log file banegi aur terminal mein bhi dikhega)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("pipeline.log"),
        logging.StreamHandler()
    ]
)

# 2. .env file se credentials load karna
load_dotenv()
DB_URL = os.getenv("DB_URL")

def run_etl():
    try:
        # --- EXTRACT ---
        logging.info("Starting Extract step from DummyJSON API...")
        url = "https://dummyjson.com/products"
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Agar status 200 nahi hai to error raise karega
        data = response.json()
        df = pd.DataFrame(data["products"])
        logging.info(f"Extracted {len(df)} records.")

        # --- TRANSFORM ---
        logging.info("Starting Transform step...")
        df = df[["id", "title", "category", "price", "rating", "stock"]].copy()
        df["price_inr"] = (df["price"] * 84).round(2)
        df["category"] = df["category"].str.title()

        # --- LOAD ---
        logging.info("Loading data into PostgreSQL...")
        engine = create_engine(DB_URL)
        df.to_sql("ecommerce_products", engine, if_exists="replace", index=False)
        logging.info(f"Pipeline successful! Loaded {len(df)} rows into PostgreSQL.")

    except Exception as e:
        logging.error(f"Pipeline failed: {e}")

if __name__ == "__main__":
    run_etl()