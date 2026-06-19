# 🧹 Task 1: Algorithmic Data Wrangling & Quality Assurance
**Phase Duration:** 10 Days (Days 1 - 10)  
**Host Organization:** ApexPlanet Software Pvt. Ltd.

---

## 📌 Executive Summary & Objective

In e-commerce operations, raw data logs are frequently corrupted by system duplicates, customer entry errors, and formatting inconsistencies. Before running any database aggregations or training machine learning engines, raw transaction logs must be programmatically processed to guarantee data integrity.

The objective of this phase was to develop an automated Python-based data cleaning pipeline to ingest, profile, wrangle, and feature-engineer raw e-commerce transaction sheets, converting them into structured, analysis-ready outputs.

---

## 🔍 The Business Problem

The raw Excel transactional dataset containing transaction logs across Indian metro areas presented multiple structural vulnerabilities:
1. **Duplicate Entries**: Complete duplications of orders, which would inflate gross revenue calculations and distort volume metrics.
2. **Age Outliers**: Data entries showed customer ages exceeding 100 or falling below 18, representing data-entry errors.
3. **Data Type Inconsistencies**: Numeric fields and Date categories represented as strings, preventing mathematical indexing.
4. **Missing Values**: Customer demographic tags (Age, City) missing in multiple entries.

If left unresolved, these errors would skew average order values (AOV) and compromise subsequent statistical validations.

---

## 🛠️ Technologies Used
* **Language**: Python 3.9+
* **Libraries**: Pandas, NumPy, OpenPyXL (Excel engine)
* **IDE**: VS Code, Jupyter Notebook

---

## ⚙️ Methodology & Wrangling Rules

The cleaning pipeline `main.py` implements the following programmatic steps:
1. **Missing Data Handling**: Null demographic fields in `City` defaulted to `"Unknown"`, and missing values in `Age` replaced with the dataset median value to maintain statistical distribution.
2. **Deduplication**: Checked and dropped complete duplicate rows. This removed **8 invalid orders**, reducing the row count from **1,000** to **992**.
3. **Outlier Boundary Capping**: Customer age ranges capped at a logical range of **`18 - 100`** to filter extreme outliers.
4. **Feature Engineering & Transformation**:
   * Derived **`Order_Year`**, **`Order_Month`**, and **`Order_DayOfWeek`** columns to support temporal tracking.
   * Categorized customer age values into brackets: **`18-25`**, **`26-35`**, **`36-50`**, **`51-65`**, and **`65+`**.
5. **Standardization**: Cast string fields to proper casing (`str.title()`) and converted numerical strings to integers and floats.

---

## 📊 Outputs & Deliverables
* **Source Script**: [main.py](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task1/main.py)
* **Cleaned Dataset**: [Cleaned_Sales_Dataset.csv](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task1/Cleaned_Sales_Dataset.csv)

---

## 🚀 How to Run the Script

1. Navigate to the Task 1 directory:
   ```bash
   cd Projects/Task1
   ```
2. Run the cleaning script:
   ```bash
   python main.py
   ```
3. The script will output execution profiles and export the cleaned database file as `Cleaned_Sales_Dataset.csv`.
