
-- Q1. Overall business performance

SELECT
    ROUND(SUM(TotalAmount), 2) AS GrossRevenue,
    COUNT(DISTINCT InvoiceNo) AS TotalOrders,
    COUNT(DISTINCT CustomerID) AS TotalCustomers,
    ROUND(
        SUM(TotalAmount) / COUNT(DISTINCT InvoiceNo),
        2
    ) AS AverageOrderValue
FROM sales;


-- Q2. Top 10 countries by revenue

SELECT
    Country,
    ROUND(SUM(TotalAmount), 2) AS Revenue,
    COUNT(DISTINCT InvoiceNo) AS Orders
FROM sales
GROUP BY Country
ORDER BY Revenue DESC
LIMIT 10;


-- Q3. Top 10 identified customers

SELECT
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS Orders,
    ROUND(SUM(TotalAmount), 2) AS Revenue
FROM sales
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY Revenue DESC
LIMIT 10;


-- Q4. Identify repeat customers

SELECT
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS Orders,
    ROUND(SUM(TotalAmount), 2) AS TotalSpend
FROM customers
GROUP BY CustomerID
HAVING COUNT(DISTINCT InvoiceNo) > 1
ORDER BY TotalSpend DESC
LIMIT 10;


-- Q5. Revenue from identified vs anonymous customers

SELECT
    CASE
        WHEN CustomerID IS NULL THEN 'Anonymous'
        ELSE 'Identified'
    END AS CustomerType,
    COUNT(*) AS TransactionLines,
    ROUND(SUM(TotalAmount), 2) AS Revenue
FROM sales
GROUP BY CustomerType;


-- Q6. Month-over-month revenue growth using CTE and LAG

WITH MonthlyRevenue AS (
    SELECT
        YearMonth,
        SUM(TotalAmount) AS Revenue
    FROM sales
    WHERE YearMonth != '2011-12'
    GROUP BY YearMonth
),
RevenueComparison AS (
    SELECT
        YearMonth,
        Revenue,
        LAG(Revenue) OVER (
            ORDER BY YearMonth
        ) AS PreviousRevenue
    FROM MonthlyRevenue
)
SELECT
    YearMonth,
    ROUND(Revenue, 2) AS Revenue,
    ROUND(PreviousRevenue, 2) AS PreviousRevenue,
    ROUND(
        (Revenue - PreviousRevenue)
        * 100.0 / NULLIF(PreviousRevenue, 0),
        2
    ) AS GrowthPercentage
FROM RevenueComparison;


-- Q7. Country ranking and revenue contribution

WITH CountryRevenue AS (
    SELECT
        Country,
        SUM(TotalAmount) AS Revenue
    FROM sales
    GROUP BY Country
)
SELECT
    RANK() OVER (
        ORDER BY Revenue DESC
    ) AS RevenueRank,
    Country,
    ROUND(Revenue, 2) AS Revenue,
    ROUND(
        Revenue * 100.0 / SUM(Revenue) OVER (),
        2
    ) AS RevenueShare
FROM CountryRevenue
ORDER BY RevenueRank
LIMIT 10;


-- Q8. Products with highest potential return value

WITH ProductSales AS (
    SELECT
        StockCode,
        SUM(TotalAmount) AS SalesRevenue
    FROM sales
    GROUP BY StockCode
),
ProductReturns AS (
    SELECT
        StockCode,
        ABS(SUM(TotalAmount)) AS ReturnValue
    FROM returns
    GROUP BY StockCode
)
SELECT
    p.StockCode,
    ROUND(p.SalesRevenue, 2) AS SalesRevenue,
    ROUND(r.ReturnValue, 2) AS ReturnValue,
    ROUND(
        r.ReturnValue * 100.0 /
        NULLIF(p.SalesRevenue, 0),
        2
    ) AS ReturnValueRatio
FROM ProductSales p
INNER JOIN ProductReturns r
    ON p.StockCode = r.StockCode
ORDER BY ReturnValue DESC
LIMIT 10;
