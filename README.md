# Automated E-Commerce ETL Pipeline

An end-to-end Python ETL pipeline that extracts live e-commerce product data from the DummyJSON API, transforms it using Pandas, and loads it into a PostgreSQL database with secure environment configuration and automated logging.

## Architecture
`DummyJSON API` → `Python (Requests & Pandas)` → `PostgreSQL`

## Key Features
- **Extract:** Fetches live product data from DummyJSON REST API with timeout and HTTP error handling.
- **Transform:** Filters key columns, converts USD to INR, and standardizes category names using Pandas.
- **Load:** Loads cleaned data into PostgreSQL (`ecommerce_products`) via SQLAlchemy & `psycopg`.
- **Security & Observability:** Uses `python-dotenv` (`.env`) for credentials and `logging` (`pipeline.log`) for tracking runs.

## How to Run Locally
1. Clone the repo and install dependencies:
   `pip install -r requirements.txt`
2. Create a `.env` file with:
   `DB_URL=postgresql+psycopg://username:password@localhost:5432/your_database`
3. Run the script:
   `python etl_pipeline.py`
   ## Output Preview

### 1. Python ETL Pipeline Execution
![Python Pipeline Output](output(py).png)

### 2. PostgreSQL Database Table (`ecommerce_products`)
![PostgreSQL Table Output](output(psql).png)
