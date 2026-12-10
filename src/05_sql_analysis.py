
import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DB_PATH = BASE_DIR / "data" / "retail.db"
SQL_PATH = BASE_DIR / "sql" / "business_analysis.sql"
REPORT_DIR = BASE_DIR / "reports" / "sql"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

queries = SQL_PATH.read_text(
    encoding="utf-8"
).split(";")

with sqlite3.connect(DB_PATH) as conn:

    query_number = 0

    for query in queries:

        query = query.strip()

        if not query:
            continue

        query_number += 1

        print("\n" + "=" * 65)
        print(f"QUERY {query_number}")
        print("=" * 65)

        result = pd.read_sql_query(query, conn)

        print(result.to_string(index=False))

        result.to_csv(
            REPORT_DIR / f"query_{query_number:02d}.csv",
            index=False
        )

print("\nAll SQL queries executed successfully.")
print("Reports saved in:", REPORT_DIR)
