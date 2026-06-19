# 🗂️ Portfolio Restructuring & Mapping Plan
**Objective:** Clean up the repository hierarchy, resolve missing documentation blocks, and add advanced cloud/machine learning modules.

---

## 📁 1. Project Directory Mapping (Final Architecture)

Below is the clean, structured directory mapping. This directory layout will be reflected in both the root `README.md` and the final deployment build.

```
Ramavath-siddu-Data-Analytics-Internship-Portfolio/
├── Assets/                               # Shared visuals and media files
│   ├── Presentation/                    # Slide decks for stakeholders
│   └── Screenshots/                     # Power BI and Seaborn charts
├── Documentation/                       # Evaluation reviews and audit plans
│   ├── PORTFOLIO_AUDIT_REPORT.md        # Comprehensive multi-role audit
│   ├── UI_UX_IMPROVEMENT_PLAN.md        # Visual design standards
│   ├── PORTFOLIO_RESTRUCTURING_PLAN.md  # File organization layouts
│   ├── BRANDING_AND_DEPLOYMENT.md       # Personal branding & GitHub Pages setup
│   ├── EVALUATOR_DOCUMENTATION.md       # Technical grading reference
│   └── PORTFOLIO_SUMMARY.md             # Executive metrics summary
├── Projects/                            # Codebases and analytical scripts
│   ├── Task1/                           # Data Wrangling & Quality Assurance
│   │   ├── main.py                      # Pandas cleaning pipeline script
│   │   ├── Cleaned_Sales_Dataset.csv    # Cleaned outputs
│   │   └── README.md                    # Wrangling documentation [NEW]
│   ├── Task2/                           # Database Modeling & SQL Queries
│   │   ├── main.py                      # SQLite ingestion script
│   │   ├── SQL_Queries.sql              # Core KPI aggregations
│   │   ├── SQL_Results.txt              # Query execution log outputs
│   │   └── README.md                    # Database design documentation [NEW]
│   ├── Task3/                           # Customer Segmentation & Power BI Modeling
│   │   ├── main.py                      # Value segmentation script
│   │   ├── sales_analysis.db            # Local SQLite database file
│   │   ├── PowerBI_Sales_Fact.csv       # Modeling schema extracts
│   │   └── README.md                    # Segmentation documentation [NEW]
│   ├── Task4/                           # Statistical Inference & Storytelling
│   │   ├── run_hypothesis_testing.py    # SciPy hypothesis test script
│   │   ├── statistical_results.txt      # P-value execution outputs
│   │   └── README.md                    # Hypothesis testing documentation
│   └── Task5/                           # Advanced ML & Cloud Analytics [NEW]
│       ├── cohort_retention.py          # Customer churn cohort calculations
│       ├── recommendation_engine.py     # Product recommendation system script
│       ├── gcp_bigquery_migration.md    # GCP database schema and views guide
│       └── README.md                    # Cloud & ML documentation
├── Resume/                              # Professional Resume assets
│   └── Resume.md                        # Recruiter-friendly markdown resume
├── Video Script/                        # Portfolio walkthrough scripts
│   └── LinkedIn_Video_Script.md         # 3.5 Minute presentation script
├── Website/                             # Production UI layout code
│   ├── index.html                       # Responsive HTML page
│   ├── style.css                        # Premium glassmorphic SaaS styles
│   └── script.js                        # Dynamic visual effects and counters
├── README.md                            # Main repository homepage
└── portfolio.jpeg                       # Candidate brand image
```

---

## 🔨 2. Action Items & File Status

### New Documentation Additions
* **Task 1 README**: Explain the data profiling rules, deduplication filters, age caps, and temporal derivations.
* **Task 2 README**: Detail the normalization process, table structures, index logic, and SQL views.
* **Task 3 README**: Document the RF-monetary value-scoring logic, DAX measures, and dashboard views.
* **Task 5 README**: Document customer decay insights, recommendation logic, and GCP Looker architectures.

### Code Additions (Task 5: Advanced Analytics Gaps)
* **`Projects/Task5/cohort_retention.py`**: Reads transactional records, maps customers to monthly cohorts based on first purchase, tracks active months, and outputs a customer retention matrix CSV.
* **`Projects/Task5/recommendation_engine.py`**: Prepares user-item interaction scores, calculates item similarity matrices in Pandas, and generates recommendations to address the "draft recommender engine" requirement from the Recruiter Review.
* **`Projects/Task5/gcp_bigquery_migration.md`**: Provides full GCP BigQuery DDL schema, optimized partitioning/clustering guidelines, and Looker views.

---

## 🎨 3. UI/UX Restructuring Checkpoints
* Integrate the **Task 5 Project Card** in `index.html`.
* Ensure that project cards connect to the respective subfolders (`Projects/Task1/README.md`, `Projects/Task2/README.md`, etc.).
* Strip resume links from the contact layout to avoid redundancies and maintain clean branding.
