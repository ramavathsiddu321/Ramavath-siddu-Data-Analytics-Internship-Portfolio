# 📊 Task 3: Customer Value Segmentation & BI Dashboarding
**Phase Duration:** 12 Days (Days 25 - 36)  
**Host Organization:** ApexPlanet Software Pvt. Ltd.

---

## 📌 Executive Summary & Objective

Simple descriptive summaries are insufficient for high-ticket marketing targeting. To scale customer lifetime value (CLV), a company must identify behavioral value cohorts, segmenting transactional users into actionable profiles.

The objective of this phase was to import the SQLite database into **Power BI Desktop**, structure a multi-dimensional star schema, develop complex **DAX measures**, and design a composite **RF-AOV value-scoring index** to classify the customer base into distinct tiers.

---

## 🔍 The Business Problem

The e-commerce platform has a high gross sales volume but lacks customer tier categorization. High-value customers who place multiple large-ticket orders are treated identically to single-purchase discount buyers. 

Developing a customer value matrix allows the marketing team to design target retention campaigns for high-ticket buyers and identify geographic regions driving the most value.

---

## 🛠️ Technologies Used
* **Business Intelligence Tool**: Power BI Desktop
* **Language**: DAX, Python (for value-scoring scripts)
* **IDE**: VS Code, Jupyter Notebook

---

## 📐 Customer Value Index Modeling

A custom value index was calculated in Python and ingested into the model.

### A. Scoring Logic
1. **Frequency Score (1 - 5)**: Evaluated based on total orders placed by a specific `Customer_ID`.
2. **Monetary Score (1 - 5)**: Evaluated based on total sales spend by a specific `Customer_ID`.
3. **Composite Index**: Weighted combination of both metrics used to segment customer profiles:
   * **High-Value Customers**: Driving multiple high-ticket purchases (represented **4%** of the customer base, driving ₹2.68M in gross sales).
   * **Medium-Value Customers**: Consistent buyers with average ticket sizes (represented **12.8%** of the base, driving ₹45.78M in gross sales).
   * **Low-Value Customers**: Single-purchase buyers with smaller ticket sizes (represented **83.2%** of the base, driving ₹90.94M).

---

## 🧪 DAX Formulas Written

The following DAX formulas were designed to calculate performance:

* **Average Order Value (AOV)**:
  $$AOV = \frac{\text{Total Revenue}}{\text{Total Orders}}$$
  * *DAX Code*: `AOV = DIVIDE(SUM(sales[Total_Sales]), COUNT(sales[Order_ID]))`
* **Customer Lifetime Value (CLV)**:
  $$CLV = \frac{\text{Total Revenue}}{\text{Unique Customers}}$$
  * *DAX Code*: `CLV = DIVIDE(SUM(sales[Total_Sales]), DISTINCTCOUNT(sales[Customer_ID]))`

---

## 📈 Key Visual Discoveries

* **The Elite Core**: High-Value (4%) and Medium-Value (12.8%) segments generate **34.7% of total revenue (₹48.5M)** and represent all repeat purchases on the platform.
* **Product Anchor**: **Electronics** accounts for **36.43% of total revenue (₹50.8M)**, led by Laptops and Mobiles.
* **Geographical Strongholds**: **Patna** (₹19.3M) and **Kolkata** (₹18.9M) are the top revenue hubs.

---

## 📁 Outputs & Deliverables
* **Database File**: [sales_analysis.db](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task3/sales_analysis.db)
* **Python Segmentation Script**: [main.py](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task3/main.py)
* **Sales Schema Extract**: [PowerBI_Sales_Fact.csv](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task3/PowerBI_Sales_Fact.csv)
* **Customer Segments Output**: [Customer_Segments.csv](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task3/Customer_Segments.csv)

---

## 🚀 How to Run the Script

1. Navigate to the Task 3 directory:
   ```bash
   cd Projects/Task3
   ```
2. Run the customer segmentation score generator:
   ```bash
   python main.py
   ```
3. Load the output file `Customer_Segments.csv` into Power BI to inspect the customer value relationships.
