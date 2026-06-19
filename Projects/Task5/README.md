# 🔮 Task 5: Advanced Cloud Integration & Predictive ML Recommender
**Phase Duration:** 8 Days (Days 53 - 60)  
**Host Organization:** ApexPlanet Software Pvt. Ltd.

---

## 📌 Executive Summary & Objective

To bridge the gap between basic business metrics and enterprise data systems, this final capstone phase integrates predictive machine learning, customer cohort tracking, and cloud analytics.

The objective of this phase was to address the critical feedback areas identified in the portfolio evaluation:
1. **Model Customer Churn**: Compute customer cohort decay matrices to diagnose the e-commerce platform's low 4.0% retention rate.
2. **Predictive Recommendation Engine**: Implement a Python-based product recommendation script using collaborative filtering.
3. **Cloud Readiness**: Author a migration and optimization guide to transition the database from SQLite to **Google Cloud BigQuery**.

---

## 🛠️ Technologies Used
* **Languages**: Python (Pandas, Scikit-Learn, NumPy, Seaborn, Matplotlib), SQL
* **Cloud Platform**: Google Cloud Platform (BigQuery DDL, Looker Studio)
* **IDE**: VS Code

---

## 📐 Completed Advanced Modules

### 1. MoM Cohort Retention Matrix (`cohort_retention.py`)
Tracks customer cohorts based on their first transaction month, mapping retention rates over the subsequent 12 months.
* **Algorithm**: Maps customer orders to monthly cohorts. Aggregates monthly active users (MAU) per cohort and divides by the cohort base size to get retention rates.
* **Findings**: Confirms the initial "leaky bucket" hypothesis. Customer retention decays to nearly **0%** by Month 3 across almost all monthly cohorts, validating the need for automated post-purchase email and SMS engagement loops.
* **Heatmap output**: [cohort_retention_heatmap.png](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task5/cohort_retention_heatmap.png)

### 2. Product Recommendation Engine (`recommendation_engine.py`)
An item-based collaborative filtering recommender designed to increase shopping basket size during checkout.
* **Algorithm**: Prepares a User-Item interaction matrix using total purchase quantities. Standardizes the columns and calculates a cosine-similarity matrix between products. Multiplies the similarity matrix by customer vectors to output purchase likelihood scores, masking already purchased products.
* **Output CSV**: [product_recommendations.csv](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task5/product_recommendations.csv)

### 3. GCP BigQuery Migration Guide (`gcp_bigquery_migration.md`)
Maps the SQLite schema into Google Cloud BigQuery, optimizing DDL partition filters and data warehouse aggregations.
* **Optimization**: Partitions tables daily by `Order_Date` and clusters by `Customer_ID` and `Product` to lower query scans and optimize processing costs.
* **Migration Guide**: [gcp_bigquery_migration.md](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task5/gcp_bigquery_migration.md)

---

## 📁 Outputs & Deliverables
* **Cohort Calculator**: [cohort_retention.py](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task5/cohort_retention.py)
* **Cohort Heatmap**: [cohort_retention_heatmap.png](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task5/cohort_retention_heatmap.png)
* **Recommender Script**: [recommendation_engine.py](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task5/recommendation_engine.py)
* **Product Recommendations**: [product_recommendations.csv](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task5/product_recommendations.csv)
* **BigQuery DDL Guide**: [gcp_bigquery_migration.md](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task5/gcp_bigquery_migration.md)

---

## 🚀 How to Run the Scripts

1. Navigate to the Task 5 directory:
   ```bash
   cd Projects/Task5
   ```
2. Run the cohort retention script:
   ```bash
   python cohort_retention.py
   ```
3. Run the recommendation engine script:
   ```bash
   python recommendation_engine.py
   ```
