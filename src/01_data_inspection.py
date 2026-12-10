
import pandas as pd
from pathlib import Path

# Locate the dataset
DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "Online Retail.xlsx"

print("Loading dataset...")

df = pd.read_excel(DATA_PATH)

print("\n===== DATASET DIMENSIONS =====")
print(f"Rows: {df.shape[0]:,}")
print(f"Columns: {df.shape[1]}")

print("\n===== FIRST 5 RECORDS =====")
print(df.head().to_string())

print("\n===== DATA TYPES =====")
print(df.dtypes)

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== DUPLICATE RECORDS =====")
print(df.duplicated().sum())

print("\n===== STATISTICAL SUMMARY =====")
print(df.describe().to_string())

print("\n===== UNIQUE VALUES =====")
print(df.nunique())

print("\n===== DATE RANGE =====")
print("Start:", df["InvoiceDate"].min())
print("End:", df["InvoiceDate"].max())
