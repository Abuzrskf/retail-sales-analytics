
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

print("Loading raw dataset...")

df = pd.read_excel(DATA_DIR / "Online Retail.xlsx")

original_rows = len(df)

# 1. Remove exact duplicates
duplicates = df.duplicated().sum()
df = df.drop_duplicates().copy()

# 2. Standardize data types
df["InvoiceNo"] = df["InvoiceNo"].astype(str)
df["StockCode"] = df["StockCode"].astype(str)
df["CustomerID"] = df["CustomerID"].astype("Int64")

# 3. Handle missing product descriptions
df["Description"] = (
    df["Description"]
    .fillna("Unknown Product")
    .str.strip()
)

df["Country"] = df["Country"].str.strip()

# 4. Identify cancellation invoices
df["IsCancelled"] = df["InvoiceNo"].str.startswith("C")

# 5. Calculate transaction value
df["TotalAmount"] = (
    df["Quantity"] * df["UnitPrice"]
).round(2)

# 6. Feature engineering
df["Year"] = df["InvoiceDate"].dt.year
df["Month"] = df["InvoiceDate"].dt.month
df["YearMonth"] = df["InvoiceDate"].dt.strftime("%Y-%m")
df["DayOfWeek"] = df["InvoiceDate"].dt.day_name()
df["Hour"] = df["InvoiceDate"].dt.hour

# 7. Separate valid paid sales
sales = df[
    (df["Quantity"] > 0)
    & (df["UnitPrice"] > 0)
    & (~df["IsCancelled"])
].copy()

# 8. Separate potential returns
returns = df[
    (df["Quantity"] < 0)
    & (df["UnitPrice"] > 0)
].copy()

# 9. Identify remaining unusual transactions
adjustments = df[
    ~df.index.isin(sales.index)
    & ~df.index.isin(returns.index)
].copy()

# 10. Prepare customer analysis dataset
customers = sales.dropna(subset=["CustomerID"]).copy()

# 11. Export datasets
df.to_csv(DATA_DIR / "cleaned_transactions.csv", index=False)
sales.to_csv(DATA_DIR / "valid_sales.csv", index=False)
returns.to_csv(DATA_DIR / "returns.csv", index=False)
adjustments.to_csv(DATA_DIR / "adjustments.csv", index=False)
customers.to_csv(DATA_DIR / "customer_sales.csv", index=False)

# 12. Data cleaning report
print("\n===== DATA CLEANING REPORT =====")

print(f"Original records: {original_rows:,}")
print(f"Duplicates removed: {duplicates:,}")
print(f"Cleaned transactions: {len(df):,}")
print(f"Valid sales records: {len(sales):,}")
print(f"Potential return records: {len(returns):,}")
print(f"Other adjustments: {len(adjustments):,}")
print(f"Identified customer sales: {len(customers):,}")

print("\n===== BUSINESS METRICS =====")

print(f"Gross sales: £{sales['TotalAmount'].sum():,.2f}")
print(f"Potential return value: £{abs(returns['TotalAmount'].sum()):,.2f}")
print(f"Sales invoices: {sales['InvoiceNo'].nunique():,}")
print(f"Identified customers: {customers['CustomerID'].nunique():,}")

print("\nAll datasets exported successfully.")
