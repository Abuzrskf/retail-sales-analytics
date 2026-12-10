
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid", palette="deep")

print("Loading cleaned datasets...")

sales = pd.read_csv(
    DATA_DIR / "valid_sales.csv",
    parse_dates=["InvoiceDate"],
    dtype={"StockCode": str, "InvoiceNo": str}
)

returns = pd.read_csv(DATA_DIR / "returns.csv")

# 1. Key performance indicators

revenue = sales["TotalAmount"].sum()
orders = sales["InvoiceNo"].nunique()
customers = sales["CustomerID"].nunique()
return_value = abs(returns["TotalAmount"].sum())

aov = revenue / orders
return_ratio = return_value / revenue * 100

print("\n===== KEY PERFORMANCE INDICATORS =====")

print(f"Gross Sales: £{revenue:,.2f}")
print(f"Sales After Potential Returns: £{revenue-return_value:,.2f}")
print(f"Total Orders: {orders:,}")
print(f"Identified Customers: {customers:,}")
print(f"Average Order Value: £{aov:,.2f}")
print(f"Potential Return Value Ratio: {return_ratio:.2f}%")


# 2. Monthly sales analysis

monthly_sales = (
    sales.groupby("YearMonth")["TotalAmount"]
    .sum()
    .sort_index()
)

print("\n===== MONTHLY SALES =====")
print(monthly_sales.to_string())

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=2
)

plt.title("Monthly Retail Sales")
plt.xlabel("Month")
plt.ylabel("Sales (GBP)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    REPORT_DIR / "monthly_sales.png",
    dpi=200
)

plt.close()


# 3. Country-wise revenue

country_sales = (
    sales.groupby("Country")["TotalAmount"]
    .sum()
    .sort_values(ascending=False)
)

print("\n===== TOP 10 COUNTRIES =====")
print(country_sales.head(10).to_string())

plt.figure(figsize=(10, 6))

country_sales.head(10).sort_values().plot(
    kind="barh"
)

plt.title("Top 10 Countries by Sales")
plt.xlabel("Sales (GBP)")
plt.tight_layout()

plt.savefig(
    REPORT_DIR / "country_sales.png",
    dpi=200
)

plt.close()


# 4. Product performance

product_sales = (
    sales.groupby("StockCode")
    .agg(
        Product=("Description", "first"),
        Revenue=("TotalAmount", "sum"),
        UnitsSold=("Quantity", "sum")
    )
    .sort_values("Revenue", ascending=False)
)

print("\n===== TOP 10 PRODUCTS =====")
print(product_sales.head(10).to_string())

top_products = product_sales.head(10)

plt.figure(figsize=(12, 7))

sns.barplot(
    data=top_products.reset_index(),
    x="Revenue",
    y="StockCode"
)

plt.title("Top 10 Product Codes by Sales")
plt.xlabel("Sales (GBP)")
plt.tight_layout()

plt.savefig(
    REPORT_DIR / "product_performance.png",
    dpi=200
)

plt.close()


# 5. Day-wise sales analysis

days = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

daily_sales = (
    sales.groupby("DayOfWeek")["TotalAmount"]
    .sum()
    .reindex(days, fill_value=0)
)

print("\n===== DAY-WISE SALES =====")
print(daily_sales.to_string())

plt.figure(figsize=(10, 6))

daily_sales.plot(kind="bar")

plt.title("Sales by Day of Week")
plt.ylabel("Sales (GBP)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    REPORT_DIR / "weekday_sales.png",
    dpi=200
)

plt.close()


# 6. Market concentration

uk_revenue = country_sales.get(
    "United Kingdom", 0
)

uk_share = uk_revenue / revenue * 100

anonymous_revenue = sales.loc[
    sales["CustomerID"].isna(),
    "TotalAmount"
].sum()

print("\n===== BUSINESS INSIGHTS =====")

print(f"Highest sales month: {monthly_sales.idxmax()}")
print(f"Highest monthly sales: £{monthly_sales.max():,.2f}")
print(f"Top market: {country_sales.idxmax()}")
print(f"UK revenue contribution: {uk_share:.2f}%")

print(f"Anonymous customer revenue: £{anonymous_revenue:,.2f}")
print(f"Anonymous revenue share: {anonymous_revenue/revenue*100:.2f}%")

print(f"Highest sales weekday: {daily_sales.idxmax()}")

# 7. Export analytical summaries

monthly_sales.to_csv(
    REPORT_DIR / "monthly_sales_summary.csv"
)

country_sales.to_csv(
    REPORT_DIR / "country_sales_summary.csv"
)

product_sales.to_csv(
    REPORT_DIR / "product_sales_summary.csv"
)

daily_sales.to_csv(
    REPORT_DIR / "weekday_sales_summary.csv"
)

print("\nEDA completed successfully.")
print("Charts and reports saved in:", REPORT_DIR)
