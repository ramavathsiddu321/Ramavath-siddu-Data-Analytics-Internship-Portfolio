# ☁️ Enterprise Cloud Analytics: GCP BigQuery Migration Guide
**Objective:** Migrate the local e-commerce sales database (`sales_analysis.db`) into Google Cloud BigQuery and establish an enterprise BI Looker reporting layer.

---

## 🏗️ 1. BigQuery Table DDL with Partitioning & Clustering

To optimize queries in BigQuery and control scanning costs, we partition the primary sales table by date (`Order_Date`) and cluster by key join fields (`Customer_ID`, `Product`).

```sql
-- Create Schema Dataset
CREATE SCHEMA IF NOT EXISTS apexplanet_sales;

-- Create Normalized Customers Dimension Table
CREATE OR REPLACE TABLE apexplanet_sales.dim_customers (
    Customer_ID STRING OPTIONS(description="Unique business identifier for the customer"),
    Age INT64,
    Gender STRING,
    City STRING,
    Age_Group STRING
)
CLUSTER BY Customer_ID;

-- Create Normalized Transactions Fact Table
-- Partitioned daily by Order_Date and Clustured by Customer_ID & Product
CREATE OR REPLACE TABLE apexplanet_sales.fact_sales (
    Order_ID STRING,
    Customer_ID STRING,
    Order_Date DATE,
    Product STRING,
    Category STRING,
    Quantity INT64,
    Unit_Price FLOAT64,
    Total_Sales FLOAT64,
    Order_Year INT64,
    Order_Month INT64,
    Order_DayOfWeek STRING
)
PARTITION BY Order_Date
CLUSTER BY Customer_ID, Product;
```

---

## 📊 2. Enterprise Analytics SQL Views

Recreating transactional aggregation views in BigQuery to support real-time dashboards in Looker.

### View A: Core Sales KPIs
```sql
CREATE OR REPLACE VIEW apexplanet_sales.view_sales_kpis AS
SELECT
    COUNT(Order_ID) AS Total_Orders,
    COUNT(DISTINCT Customer_ID) AS Unique_Customers,
    SUM(Total_Sales) AS Total_Revenue,
    ROUND(AVG(Total_Sales), 2) AS Average_Order_Value,
    ROUND(SUM(Total_Sales) / COUNT(DISTINCT Customer_ID), 2) AS Customer_Lifetime_Value,
    -- Retention rate calculated dynamically:
    ROUND((COUNT(DISTINCT IF(Repeat_Count >= 2, Customer_ID, NULL)) / COUNT(DISTINCT Customer_ID)) * 100, 2) AS Customer_Retention_Rate
FROM (
    SELECT *,
           COUNT(Order_ID) OVER(PARTITION BY Customer_ID) AS Repeat_Count
    FROM apexplanet_sales.fact_sales
);
```

### View B: Monthly Sales Performance
```sql
CREATE OR REPLACE VIEW apexplanet_sales.view_monthly_performance AS
SELECT
    Order_Year,
    Order_Month,
    FORMAT_DATE('%B', Order_Date) AS Month_Name,
    SUM(Total_Sales) AS Monthly_Revenue,
    COUNT(Order_ID) AS Monthly_Orders,
    ROUND(AVG(Total_Sales), 2) AS Monthly_AOV
FROM apexplanet_sales.fact_sales
GROUP BY Order_Year, Order_Month, Month_Name
ORDER BY Order_Year, Order_Month;
```

### View C: Regional Customer Revenue Hubs
```sql
CREATE OR REPLACE VIEW apexplanet_sales.view_regional_hubs AS
SELECT
    c.City,
    SUM(s.Total_Sales) AS Regional_Revenue,
    COUNT(s.Order_ID) AS Regional_Orders,
    COUNT(DISTINCT s.Customer_ID) AS Regional_Customers,
    ROUND(SUM(s.Total_Sales) / COUNT(DISTINCT s.Customer_ID), 2) AS Regional_Customer_LTV
FROM apexplanet_sales.fact_sales s
JOIN apexplanet_sales.dim_customers c ON s.Customer_ID = c.Customer_ID
GROUP BY c.City
ORDER BY Regional_Revenue DESC;
```

---

## 📈 3. Looker Studio Dashboard Connection Layout

Once the tables and views are migrated, the connection architecture follows this path:

```
[SQLite CSV Ingestion] ──> [Google Cloud Storage (GCS)] 
                                   │
                                   ▼
                       [BigQuery Ingestion Job]
                                   │
                                   ▼
                       [BigQuery SQL Views Layer]
                                   │
                                   ▼
                         [Looker Studio / BI]
```

### Key Performance Benefits in Looker:
1. **Direct Query (Live Connection)**: Because the table is partitioned, Looker queries only scan records in active date ranges, cutting cloud execution costs by up to **80%**.
2. **Aggregated Extraction**: Linking Looker directly to `apexplanet_sales.view_sales_kpis` avoids running heavy aggregates on raw transaction logs during dashboard loads.
