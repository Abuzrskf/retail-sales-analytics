
import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

DB_PATH = DATA_DIR / "retail.db"

datasets = {
    "transactions": "cleaned_transactions.csv",
    "sales": "valid_sales.csv",
    "returns": "returns.csv",
    "customers": "customer_sales.csv",
    "adjustments": "adjustments.csv"
}

with sqlite3.connect(DB_PATH) as conn:

    for table, filename in datasets.items():

        print(f"Importing {filename}...")

        df = pd.read_csv(
            DATA_DIR / filename,
            dtype={
                "InvoiceNo": str,
                "StockCode": str,
                "CustomerID": "Int64"
            }
        )

        df.to_sql(
            table,
            conn,
            if_exists="replace",
            index=False,
            chunksize=10000
        )

        print(f"{table}: {len(df):,} records imported")

    # Create indexes for efficient SQL queries

    conn.executescript("""
        CREATE INDEX IF NOT EXISTS idx_invoice
        ON sales(InvoiceNo);

        CREATE INDEX IF NOT EXISTS idx_customer
        ON sales(CustomerID);

        CREATE INDEX IF NOT EXISTS idx_country
        ON sales(Country);

        CREATE INDEX IF NOT EXISTS idx_month
        ON sales(YearMonth);

        CREATE INDEX IF NOT EXISTS idx_product
        ON sales(StockCode);
    """)

    print("\n===== DATABASE VERIFICATION =====")

    for table in datasets:

        result = conn.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()

        print(f"{table}: {result[0]:,} rows")

print("\nDatabase created successfully.")
print("Database location:", DB_PATH)
