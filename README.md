# RetailIQ — Sales & Customer Intelligence

An end-to-end data analytics project analysing real-world retail transactions using Python, SQL and Power BI to uncover sales trends, customer behaviour and business opportunities.

## Dashboard Preview

### Executive Overview
![Executive Overview](dashboards/executive_overview.png)

### Customer Intelligence
![Customer Intelligence](dashboards/customer_intelligence.png)

### Product & Returns Analysis
![Product and Returns](dashboards/product_returns.png)

## Project Overview

- 541,909 original transaction records
- 536,641 records after duplicate removal
- 38 countries in the original dataset
- 19,960 distinct sales invoices
- 4,320 customers segmented using RFM analysis
- 8 SQL business analysis queries
- 3 interactive Power BI report pages

## Technology Stack

| Technology | Application |
|---|---|
| Python | Data processing and automation |
| Pandas & NumPy | Data cleaning and feature engineering |
| Matplotlib & Seaborn | Exploratory data analysis |
| SQLite | Database management |
| SQL | Business analysis and reporting |
| Power BI | Interactive dashboards |
| DAX | Business performance measures |
| Git & GitHub | Version control |

## Analytical Workflow

1. Data acquisition and inspection
2. Data cleaning and preprocessing
3. Feature engineering
4. Exploratory data analysis
5. SQLite database development
6. SQL business analysis
7. RFM customer segmentation
8. Power BI data modelling
9. Dashboard development
10. Business recommendations

## Key Performance Indicators

| Metric | Result |
|---|---:|
| Gross sales | £10,642,110.80 |
| Potential return value | £893,979.73 |
| Sales after potential returns | £9,748,131.07 |
| Average order value | £533.17 |
| Identified purchasing customers | 4,338 |
| Potential return value ratio | 8.40% |

## Key Business Insights

- The United Kingdom accounts for 84.59% of gross sales.
- November 2011 recorded peak monthly sales of approximately £1.50 million.
- November sales increased by 30.63% compared with October.
- Anonymous customers account for 16.49% of gross sales.
- Champion customers represent 21% of segmented customers but contribute approximately 66% of estimated customer spending.
- 754 customers were classified as At Risk.
- Product-level analysis revealed unusually large potential returns and accounting adjustments.

## SQL Skills Demonstrated

- Aggregation and grouping
- WHERE and HAVING clauses
- CASE expressions
- Common Table Expressions
- INNER JOIN
- Window functions
- RANK and LAG
- Month-over-month growth analysis

## Business Recommendations

- Prioritize retention of high-value customers.
- Develop targeted customer reactivation campaigns.
- Prepare inventory ahead of historically strong sales periods.
- Investigate unusually high product return values.
- Improve customer identification and loyalty programmes.

## Dataset

Source: [UCI Online Retail Dataset](https://archive.ics.uci.edu/dataset/352/online+retail)

The dataset covers transactions from December 2010 to December 2011.

Raw and generated datasets are excluded from Git version control. Download the original Excel dataset and place it in the data directory as `Online Retail.xlsx`.

## Reproducing the Analysis

Install the dependencies using `pip install -r requirements.txt`.

Execute the six Python scripts inside the src directory in numerical order.

## Limitations

- December 2011 contains only nine days of transaction data.
- Potential returns are not individually reconciled with original purchases.
- Gross sales may include some accounting adjustments.
- Merchandise classification uses a preliminary stock-code rule.
- RFM segmentation uses analyst-defined scoring thresholds.
- Profitability cannot be calculated because product cost information is unavailable.

## Author

Shaikh Abuzar

BE Computer Engineering | Aspiring Data Analyst