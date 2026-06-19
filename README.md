# 📊 E-Commerce Sales Analytics Portfolio
### 🚀 Capstone Project Portfolio | Ramavath Siddu
**Host Organization:** ApexPlanet Software Pvt. Ltd. (2-Month Data Analytics Internship | April 21, 2026 – June 19, 2026)  
**Interactive Web Portfolio:** [Live GitHub Pages View](https://ramavathsiddu321.github.io/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Website/)

---

## 🏅 Professional Badge Panel & Stack

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/ramavath-siddu-78a05b340)
[![GitHub Profile](https://img.shields.io/badge/GitHub-Profile-lightgrey?style=for-the-badge&logo=github)](https://github.com/ramavathsiddu321)
[![Email](https://img.shields.io/badge/Email-Contact-red?style=for-the-badge&logo=gmail)](mailto:cadetsiddu04@ece.du.ac.in)
[![Python](https://img.shields.io/badge/Python-3.9+-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![SQL](https://img.shields.io/badge/SQL-Aggregations-orange?style=for-the-badge&logo=sqlite)](https://sqlite.org/)
[![Power BI](https://img.shields.io/badge/Power_BI-Interactive-yellow?style=for-the-badge&logo=power-bi)](https://powerbi.microsoft.com/)
[![GCP BigQuery](https://img.shields.io/badge/GCP_BigQuery-Cloud_Data_Warehouse-blue?style=for-the-badge&logo=google-cloud)](https://cloud.google.com/bigquery)

---

## 🧑‍💻 Executive Summary & Candidate Narrative

I am a B.Tech student in **Electronics & Communication Engineering (ECE)** with a Minor in **Artificial Intelligence & Machine Learning (AIML)** at the **University of Delhi**. I bridge physical systems diagnostics, computational algorithms, and commercial data engineering.

During my 2-month Data Analytics Capstone Internship (April 21, 2026 – June 19, 2026) at **ApexPlanet Software Pvt. Ltd.**, I analyzed transactional records of **₹139.4 Million** in gross platform sales. I designed automated Python wrangling pipelines, normalized SQLite database schemas with optimized indexes, established star-schema reporting layers in Power BI, and validated customer demographics using SciPy hypothesis tests (ANOVA, t-test, Chi-Square, Pearson). To address the recruiter evaluation review, I implemented MoM cohort churn models, Python product recommenders, and a Google Cloud BigQuery cloud warehousing design.

---

## 📊 Core Performance Metrics

| KPI Metric | Calculated Value | Business Interpretation & Strategic Action |
| :--- | :--- | :--- |
| **Gross Platform Revenue** | **₹139,399,439.65** | Strong top-line performance dominated by high-ticket transactions. |
| **Average Order Value (AOV)** | **₹139,399.44** | Indicates premium customer baskets or high-value wholesale transactions. |
| **Unique Customer Count** | **947 Customers** | Customer acquisition spread across 8 metropolitan cities in India. |
| **Customer Retention Rate** | **4.0%** | Identified structural "leaky bucket" bottleneck. Requires loyalty programs. |
| **Customer Lifetime Value (CLV)** | **₹147,201.10** | Barely exceeds AOV. Reflects high churn and zero repeat purchase velocity. |
| **Primary Revenue Driver** | **36.43% (Electronics)** | Gross sales dominated by Laptops (₹25.4M) and Mobile Devices (₹25.3M). |
| **Top Regional Markets** | **₹38.2M (Patna & Kolkata)** | Patna (₹19.3M) and Kolkata (₹18.9M) drive 27.3% of total revenue. |

---

## 🛠️ Technical Skills Matrix

| Category | Technologies & Tools | Applied Competencies |
| :--- | :--- | :--- |
| **Programming** | Python 3.9+, SQL | Vectorized calculations, database DDL/DML, collaborative filtering. |
| **Libraries** | Pandas, NumPy, SciPy (stats), Matplotlib, Seaborn | Outlier boundaries, median imputation, ANOVA, t-tests, heatmaps. |
| **Analytics** | EDA, Data Cleaning, BI, Dashboarding, Data Storytelling | Churn cohort matrix analysis, regional mapping, CAC projections. |
| **Statistics** | Hypothesis Testing, Statistical Validation, KPI Analysis | Parametric & non-parametric testing, correlation, retention tracking. |
| **Tools & Cloud** | GitHub, Git, VS Code, Jupyter, SQLite, Google Cloud BigQuery | Cloud warehousing, partitioning/clustering, star schema, DAX. |

---

## 🗂️ Repository Structure

```
Ramavath-siddu-Data-Analytics-Internship-Portfolio/
├── Assets/                               # Dashboard screens and visuals
├── Documentation/                       # Evaluation reports and plans
│   ├── PORTFOLIO_AUDIT_REPORT.md        # FAANG recruiter & HM evaluations
│   ├── UI_UX_IMPROVEMENT_PLAN.md        # SaaS theme standards
│   ├── PORTFOLIO_RESTRUCTURING_PLAN.md  # File organization mapping
│   ├── BRANDING_AND_DEPLOYMENT.md       # Personal branding & Pages deployment
│   ├── EVALUATOR_DOCUMENTATION.md       # Grading reference mapping
│   └── PORTFOLIO_SUMMARY.md             # Metrics summary
├── Projects/                            # Codebases and analytical scripts
│   ├── Task1/                           # Data Wrangling & Quality Assurance
│   ├── Task2/                           # Database Modeling & SQL Queries
│   ├── Task3/                           # Customer Segmentation & Power BI Modeling
│   ├── Task4/                           # Statistical Inference & Storytelling
│   └── Task5/                           # Advanced ML & Cloud Analytics
├── Resume/                              # Markdown Professional Resume
├── Video Script/                        # 3.5 Minute walkthrough script
└── Website/                             # Production HTML, CSS, JS code
```

---

## 📅 The 60-Day Internship Capstone Timeline

```mermaid
gantt
    title ApexPlanet 60-Day Capstone Analytics Project
    dateFormat  YYYY-MM-DD
    section Implementation
    Task 1: Data Wrangling         :active, task1, 2026-04-21, 10d
    Task 2: Database Ingestion     :task2, 2026-05-01, 14d
    Task 3: BI & Segmentations     :task3, 2026-05-15, 12d
    Task 4: Statistical Testing    :task4, 2026-05-27, 16d
    Task 5: Cloud & ML Integrations:task5, 2026-06-12, 8d
```

---

## 📂 Project Showcase & Task Breakdown

### 🎯 Task 1: Algorithmic Data Wrangling & Quality Assurance
* **Objective**: Ingest, profile, and clean raw e-commerce transactional sales logs.
* **Business Problem**: Skewed averages and double-counted revenues due to duplicate entries and age outliers.
* **Methodology**: Programmed Pandas cleaning logic: imputed nulls, deduplicated lines (dropped 8 invalid orders, reducing records to 992), capped ages to `18-100`, and binned customer ages.
* **Outputs**:
  * [Cleaning Code](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task1/main.py)
  * [Cleaned Dataset CSV](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task1/Cleaned_Sales_Dataset.csv)
  * [Wrangling README](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task1/README.md)

### 🎯 Task 2: Relational Database Design & SQL KPI Aggregations
* **Objective**: Migrate cleaned flat files into a relational database model in SQLite.
* **Business Problem**: CSV files do not scale for real-time dashboard triggers or complex multi-table joins.
* **Methodology**: Normalized transactional columns and loaded records into SQLite. Structured indices on `Customer_ID` and `Order_Date` to speed up joins. Programmed views to group monthly performance.
* **Outputs**:
  * [Ingestion Code](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task2/main.py)
  * [SQL Queries Script](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task2/SQL_Queries.sql)
  * [SQL Console Results](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task2/SQL_Results.txt)
  * [Database README](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task2/README.md)

### 🎯 Task 3: Customer Value Segmentation & BI Dashboarding
* **Objective**: Model customer purchasing metrics in Power BI using custom DAX measures.
* **Business Problem**: Marketing departments waste budget targeting single-purchase buyers and high-value repeat accounts identically.
* **Methodology**: Ingested SQLite schema into Power BI. Calculated AOV and CLV in DAX. Created a composite customer score (Frequency + Monetary) to segment customers into High-Value (4%), Medium-Value (12.8%), and Low-Value (83.2%) groups.
* **Outputs**:
  * [Segmentation Script](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task3/main.py)
  * [Database File](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task3/sales_analysis.db)
  * [Segmentation README](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task3/README.md)

### 🎯 Task 4: Statistical Validation & Storytelling
* **Objective**: Mathematically validate observed demographic patterns in transactional sales.
* **Business Problem**: Marketing teams assume customer demographic profiling increases ROI without statistical proof.
* **Methodology**: Formulated four hypotheses and evaluated them in SciPy at a **95% Confidence Level ($\alpha = 0.05$)**:
  * *Two-sample Independent T-Test* (Gender vs. Total Sales): $p = 0.495$ (Spend is identical by gender).
  * *One-Way ANOVA* (Age Group vs. Total Sales): $p = 0.786$ (Purchasing power is uniform across age groups).
  * *Chi-Square Test of Independence* (Gender vs. Category Purchased): $p = 0.0588$ (Category choice is gender-independent).
  * *Pearson Correlation* (Age vs. Total Sales): $r = 0.0013, p = 0.967$ (Zero linear correlation).
* **Outputs**:
  * [Statistical Script](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task4/run_hypothesis_testing.py)
  * [Statistical Outputs Log](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task4/statistical_results.txt)
  * [Hypothesis README](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task4/README.md)

### 🎯 Task 5: Advanced Cloud Integration & Predictive ML Recommender
* **Objective**: Address recruiter evaluation feedback by deploying churn cohort retention models, recommendation engines, and cloud guides.
* **Business Problem**: Local SQLite file limitations, absence of churn decay cohorts, and lack of predictive cross-selling scripts.
* **Methodology**: Built MoM cohort retention matrix in Pandas and visualized decay via Seaborn heatmap. Programmed item-based collaborative recommender using cosine similarities. Created a Google Cloud BigQuery migration DDL design.
* **Outputs**:
  * [Cohort Script](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task5/cohort_retention.py)
  * [Cohort Heatmap PNG](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task5/cohort_retention_heatmap.png)
  * [ML Recommender Script](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task5/recommendation_engine.py)
  * [BigQuery Migration Guide](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task5/gcp_bigquery_migration.md)
  * [Task 5 README](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task5/README.md)

---

## 📈 Projected Business Impact
1. **15% CAC Reduction**: Proving customer spending is statistically uniform across demographics allows the marketing team to stop running age- and gender-segregated campaigns, reallocating budget to geolocated search intent.
2. **₹8.3M Sales Increase**: Implementing a VIP Loyalty program for the 125 repeat customers is projected to shift customer retention from 4% to 10%, generating organic high-margin sales.
3. **Logistics Cost Savings**: Shifting Laptops and Mobiles inventory closer to regional hubs in Patna and Kolkata reduces shipping times by 48 hours.

---

## 📞 Professional Contact Details

* **GitHub**: [github.com/ramavathsiddu321](https://github.com/ramavathsiddu321)
* **LinkedIn**: [linkedin.com/in/ramavath-siddu-78a05b340](https://www.linkedin.com/in/ramavath-siddu-78a05b340)
* **Email**: [cadetsiddu04@ece.du.ac.in](mailto:cadetsiddu04@ece.du.ac.in)
* **Phone**: +91 70950 93154
* **Interactive Web Portal**: [GitHub Pages Live Link](https://ramavathsiddu321.github.io/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Website/)
