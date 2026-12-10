
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
REPORT_DIR = BASE_DIR / "reports"

print("Loading customer transactions...")

sales = pd.read_csv(
    DATA_DIR / "customer_sales.csv",
    parse_dates=["InvoiceDate"],
    dtype={"StockCode": str, "CustomerID": "Int64"}
)

returns = pd.read_csv(
    DATA_DIR / "returns.csv",
    dtype={"StockCode": str, "CustomerID": "Int64"}
)

# 1. Exclude known non-merchandise charges

excluded_codes = [
    "DOT", "POST", "M", "AMAZONFEE",
    "BANK CHARGES", "C2", "D", "CRUK"
]

sales = sales[
    ~sales["StockCode"].isin(excluded_codes)
].copy()

returns = returns[
    ~returns["StockCode"].isin(excluded_codes)
].copy()

returns = returns.dropna(subset=["CustomerID"])

# 2. Set historical reference date

reference_date = pd.Timestamp("2011-12-10")

# 3. Calculate RFM metrics

rfm = sales.groupby("CustomerID").agg(
    Recency=("InvoiceDate", lambda x:
             (reference_date - x.max().normalize()).days),
    Frequency=("InvoiceNo", "nunique"),
    GrossMonetary=("TotalAmount", "sum")
)

# 4. Account for potential returns

return_values = (
    returns.groupby("CustomerID")["TotalAmount"]
    .sum()
    .abs()
    .rename("PotentialReturnValue")
)

rfm = rfm.join(return_values)

rfm["PotentialReturnValue"] = (
    rfm["PotentialReturnValue"].fillna(0)
)

rfm["Monetary"] = (
    rfm["GrossMonetary"]
    - rfm["PotentialReturnValue"]
).round(2)

# 5. Separate non-positive spending customers

review = rfm[rfm["Monetary"] <= 0].copy()

rfm = rfm[rfm["Monetary"] > 0].copy()

# 6. Assign scores from 1 to 5

rfm["R_Score"] = np.ceil(
    rfm["Recency"].rank(
        pct=True, ascending=False
    ) * 5
).astype(int)

rfm["F_Score"] = np.ceil(
    rfm["Frequency"].rank(pct=True) * 5
).astype(int)

rfm["M_Score"] = np.ceil(
    rfm["Monetary"].rank(pct=True) * 5
).astype(int)

# 7. Calculate combined RFM score

rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str)
    + rfm["F_Score"].astype(str)
    + rfm["M_Score"].astype(str)
)

# 8. Assign customer segments

conditions = [
    (rfm["R_Score"] >= 4)
    & (rfm["F_Score"] >= 4)
    & (rfm["M_Score"] >= 4),

    (rfm["R_Score"] >= 3)
    & (rfm["F_Score"] >= 4),

    (rfm["R_Score"] <= 2)
    & (rfm["F_Score"] >= 3),

    (rfm["R_Score"] >= 4)
    & (rfm["F_Score"] <= 3),

    (rfm["R_Score"] <= 2)
    & (rfm["F_Score"] <= 2)
]

segments = [
    "Champions",
    "Loyal Customers",
    "At Risk",
    "Potential Loyalists",
    "Hibernating"
]

rfm["Segment"] = np.select(
    conditions,
    segments,
    default="Needs Attention"
)

# 9. Segment-level business analysis

summary = rfm.groupby("Segment").agg(
    Customers=("RFM_Score", "count"),
    AverageRecency=("Recency", "mean"),
    AverageFrequency=("Frequency", "mean"),
    TotalMonetary=("Monetary", "sum"),
    AverageMonetary=("Monetary", "mean")
).round(2)

summary["CustomerShare"] = (
    summary["Customers"] / len(rfm) * 100
).round(2)

summary["MonetaryShare"] = (
    summary["TotalMonetary"]
    / summary["TotalMonetary"].sum() * 100
).round(2)

summary = summary.sort_values(
    "TotalMonetary", ascending=False
)

# 10. Display results

print("\n===== RFM SUMMARY =====")

print(f"Reference date: {reference_date.date()}")
print(f"Segmented customers: {len(rfm):,}")
print(f"Customers requiring review: {len(review):,}")

print("\n===== CUSTOMER SEGMENTS =====")
print(summary.to_string())

print("\n===== TOP 10 CUSTOMERS =====")

print(
    rfm.sort_values(
        "Monetary", ascending=False
    ).head(10).to_string()
)

# 11. Generate charts

sns.set_theme(style="whitegrid")

plt.figure(figsize=(11, 6))

sns.barplot(
    data=summary.reset_index(),
    x="Customers",
    y="Segment",
    hue="Segment",
    legend=False
)

plt.title("Customer Distribution by RFM Segment")
plt.tight_layout()

plt.savefig(
    REPORT_DIR / "rfm_customer_distribution.png",
    dpi=200
)

plt.close()

plt.figure(figsize=(11, 6))

sns.barplot(
    data=summary.reset_index(),
    x="TotalMonetary",
    y="Segment",
    hue="Segment",
    legend=False
)

plt.title("Customer Spending by RFM Segment")
plt.xlabel("Estimated Spending After Potential Returns (GBP)")
plt.tight_layout()

plt.savefig(
    REPORT_DIR / "rfm_segment_revenue.png",
    dpi=200
)

plt.close()

# 12. Export results

rfm.to_csv(DATA_DIR / "rfm_customers.csv")

review.to_csv(DATA_DIR / "rfm_review.csv")

summary.to_csv(REPORT_DIR / "rfm_summary.csv")

print("\nRFM analysis completed successfully.")
