# Project Summary — ApexPlanet Sales Analysis
### 🎓 Internship Capstone Project — Task 4
**Document Purpose**: A recruiter-friendly, technical summary detailing the dataset profile, database architecture, key transaction KPIs, and major analysis findings.

---

## 📊 1. Dataset Profile & Data Ingestion

The analysis utilizes the **ApexPlanet E-Commerce Transactional Dataset**, which captures customer orders, pricing, quantities, and demographic profiles.

### Technical Metrics
* **Total Transactions**: 1,000 records
* **Total Features**: 16 columns
* **Missing Values**: 0 (cleaned of nulls during data preparation)
* **Duplicate Rows**: 0 (deduplicated during cleaning)
* **Date Range**: January 1, 2025, to January 5, 2026

### Schema Definition
The dataset contains the following cleaned columns:
* **Order_ID** *(object)*: Unique alphanumeric identifier for each order.
* **Order_Date** *(datetime64[ns])*: The timestamp when the order was placed.
* **Customer_ID** *(object)*: Unique alphanumeric identifier for each customer.
* **Customer_Name** *(object)*: Sanitized name of the customer.
* **Age** *(int32)*: Customer's age (capped at range 18 to 100).
* **Gender** *(object)*: Customer's gender (Male/Female).
* **City** *(object)*: Billing/shipping city of the customer.
* **Product** *(object)*: Name of the purchased item.
* **Category** *(object)*: Product category (Electronics, Education, Grocery, Furniture, Fashion).
* **Quantity** *(int64)*: Units purchased per transaction.
* **Unit_Price** *(float64)*: List price per unit.
* **Total_Sales** *(float64)*: Gross sales value (Quantity × Unit_Price).
* **Order_Year** *(int64)*: Extracted year of purchase.
* **Order_Month** *(int64)*: Extracted month of purchase (1–12).
* **Order_DayOfWeek** *(object)*: Extracted day name of the purchase.
* **Age_Group** *(category)*: Binned ages into groups: `18-25`, `26-35`, `36-50`, `51-65`, and `65+`.

---

## 🗄️ 2. Relational Database Structure (SQLite)

During the data engineering phase (Task 2 & 3), the flat dataset was ingested into an SQLite database (`sales_analysis.db`) to enable normalized, relational queries. The database is structured as follows:

```mermaid
erDiagram
    SALES ||--|| CUSTOMER_SEGMENTS : "links via Customer_ID"
    SALES {
        string Order_ID PK
        datetime Order_Date
        string Customer_ID FK
        string Customer_Name
        int Age
        string Gender
        string City
        string Product
        string Category
        int Quantity
        float Unit_Price
        float Total_Sales
        int Order_Year
        int Order_Month
        string Order_DayOfWeek
        string Age_Group
    }
    CUSTOMER_SEGMENTS {
        string Customer_ID PK
        float Revenue "Sum of Total_Sales"
        int Orders "Count of Order_ID"
        float AOV "Average Order Value"
        float Revenue_Score
        float Frequency_Score
        float AOV_Score
        float Composite_Score
        string Segment "High/Medium/Low Value"
    }
```

*Note: In the SQL engine, a normalized, two-table join setup (`customers` and `orders` tables joined on `Customer_ID`) was simulated to measure performance and execute complex queries.*

---

## 📈 3. Key Performance Indicators (KPIs)

Below are the core transactional and customer-level metrics computed from the dataset:

* **Total Gross Revenue**: **₹139,399,439.65** (~₹139.4M)
* **Total Orders Placed**: **992**
* **Unique Customers**: **947**
* **Average Order Value (AOV)**: **₹139,399.44**
* **Customer Lifetime Value (CLV)**: **₹147,201.10**
* **Repeat Customers**: **38** (customers with $\ge$ 2 purchases)
* **Customer Retention Rate**: **4.0%**
* **Average Purchase Frequency**: **1.05 orders per customer**

---

## 🔍 4. Major Findings

### A. Product Category & Product Performance
* **Dominant Category**: **Electronics** is the leading revenue driver, generating **₹50,778,581.70 (36.43% share)** across 354 orders.
* **Secondary Categories**:
  * **Education**: ₹25,031,689.40 (17.96% share)
  * **Grocery**: ₹22,231,711.28 (15.95% share)
  * **Furniture**: ₹21,521,561.48 (15.44% share)
  * **Fashion**: ₹19,835,895.79 (14.23% share)
* **Top-Grossing Products**: Laptops and Mobiles dominate, accounting for virtually the entirety of the Electronics revenue:
  * **Laptop**: ₹25,443,008.51 (170 orders)
  * **Mobile**: ₹25,335,573.19 (184 orders)
  * **Book** (Education): ₹25,031,689.40 (178 orders)
  * **Rice** (Grocery): ₹22,231,711.28 (153 orders)

### B. Geographical Revenue Hubs
Sales are concentrated in primary regional centers across India, with Patna leading:
1. **Patna**: ₹19,285,966.89 (135 orders, 134 customers)
2. **Kolkata**: ₹18,884,349.57 (133 orders, 132 customers)
3. **Bengaluru**: ₹18,773,574.32 (122 orders, 120 customers)
4. **Mumbai**: ₹18,757,050.17 (131 orders, 130 customers)
5. **Hyderabad**: ₹17,166,766.87 (125 orders, 125 customers)
6. **Delhi**: ₹16,097,079.00 (125 orders, 124 customers)
7. **Pune**: ₹14,513,175.90 (99 orders, 99 customers)
8. **Gaya**: ₹14,380,859.39 (117 orders, 117 customers)

### C. Temporal Trends
* **Monthly Trends**: In 2025, revenue peaked in **March** (**₹13,059,899.94** across 89 orders), with consistent sales of ₹9M to ₹12M monthly. January 2026 represents a partial month with ₹809k revenue across 5 orders.
* **Weekly Patterns**: Wednesday is the top sales day by revenue (**₹21,549,419.11** across 146 orders), but Tuesday holds the highest average transaction size (**₹151,624.06**).

### D. Customer Demographics
* **Gender Split**: 
  * **Male Customers**: ₹72,463,550.63 revenue (51.98% share, 511 orders, ₹141,807.34 AOV)
  * **Female Customers**: ₹66,935,889.02 revenue (48.02% share, 489 orders, ₹136,883.21 AOV)
* **Age Group Breakdown**:
  * **36-50 Years**: ₹45,563,823.42 (31.6% orders, ₹144,189.31 AOV)
  * **51-65 Years**: ₹41,919,182.33 (30.9% orders, ₹136,544.57 AOV)
  * **26-35 Years**: ₹29,632,336.96 (22.1% orders, ₹135,307.47 AOV)
  * **18-25 Years**: ₹22,284,096.94 (15.9% orders, ₹141,038.59 AOV)
*Note: Statistical testing confirms that these gender and age discrepancies are not statistically significant, suggesting the demographics are balanced.*
