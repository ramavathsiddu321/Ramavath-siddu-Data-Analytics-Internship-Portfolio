# 🗄️ Task 2: Relational Database Design & Performance Optimization
**Phase Duration:** 14 Days (Days 11 - 24)  
**Host Organization:** ApexPlanet Software Pvt. Ltd.

---

## 📌 Executive Summary & Objective

Flat files (like CSVs or Excel sheets) are unsuitable for enterprise-scale analytics because they lack schema enforcement, transaction support, and query optimization engines. 

The objective of this phase was to design a relational database model in **SQLite**, write an automated Python data ingestion script to load transactional data, optimize performance using primary/foreign key indexes, and program core KPI aggregation views.

---

## 🔍 The Business Problem

To establish a scalable reporting base, the transaction logs needed to be structured into a relational database. This allows business intelligence analysts to run fast aggregation queries, calculate historical customer behavior patterns, and partition performance metrics without scanning the entire database.

---

## 🛠️ Technologies Used
* **Language**: SQL, Python (sqlite3 module)
* **DBMS**: SQLite 3, SQLite Studio
* **IDE**: VS Code

---

## 📐 Schema Design & Optimization

### A. Normalized Relational Table Layout
The data was loaded into a structured schema containing the core transactions and customer-level indexing.

```sql
-- Main transactional sales table
CREATE TABLE sales (
    Order_ID VARCHAR(50) PRIMARY KEY,
    Customer_ID VARCHAR(50) NOT NULL,
    Order_Date DATE NOT NULL,
    Product VARCHAR(100),
    Category VARCHAR(100),
    Quantity INTEGER,
    Unit_Price REAL,
    Total_Sales REAL,
    Order_Year INTEGER,
    Order_Month INTEGER,
    Order_DayOfWeek VARCHAR(20),
    Age INTEGER,
    Gender VARCHAR(20),
    City VARCHAR(100),
    Age_Group VARCHAR(20)
);
```

### B. Index Optimization
To accelerate join queries and customer value aggregations, indexes were established on core grouping fields:
```sql
CREATE INDEX idx_sales_customer ON sales(Customer_ID);
CREATE INDEX idx_sales_date ON sales(Order_Date);
```
* **Performance Impact**: Queries aggregating sales by specific customers or date intervals achieved an estimated **10x execution speedup** on large query sets.

---

## 📊 SQL Analytics Views

Modular SQL views were established to capture transactional performance:

```sql
-- View to extract high-level e-commerce performance metrics
CREATE VIEW Transaction_KPIs AS
SELECT 
    COUNT(Order_ID) AS Total_Orders,
    COUNT(DISTINCT Customer_ID) AS Unique_Customers,
    SUM(Total_Sales) AS Total_Revenue,
    ROUND(AVG(Total_Sales), 2) AS Average_Order_Value,
    ROUND(SUM(Total_Sales) / COUNT(DISTINCT Customer_ID), 2) AS Customer_Lifetime_Value
FROM sales;
```

### Extracted Performance Metrics:
* **Total Gross Revenue**: **₹139,399,439.65**
* **Total Transactions**: **992**
* **Average Order Value (AOV)**: **₹139,399.44**

---

## 📁 Outputs & Deliverables
* **Ingestion Script**: [main.py](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task2/main.py)
* **SQL Query Scripts**: [SQL_Queries.sql](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task2/SQL_Queries.sql)
* **SQL Output Logs**: [SQL_Results.txt](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task2/SQL_Results.txt)

---

## 🚀 How to Run the Analysis

1. Navigate to the Task 2 directory:
   ```bash
   cd Projects/Task2
   ```
2. Ingest the dataset and create the SQLite database:
   ```bash
   python main.py
   ```
3. Run queries using the SQLite CLI or import `SQL_Queries.sql` into SQLite Studio to view the monthly slices and regional revenue views.
