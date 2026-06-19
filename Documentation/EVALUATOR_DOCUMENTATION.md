# Internship Evaluation & Technical Review Guide
### 🎓 Portfolio Component: Grading Checklist & Technical Documentation

This document serves as a grading reference for internship evaluators and technical recruiters. It maps project deliverables to the corresponding files in the repository.

---

## 📋 1. Project Directory Mapping

The table below maps the required tasks to the source files in this repository:

| Internship Phase & Duration | Key Deliverable | Source File / Path |
| :--- | :--- | :--- |
| **Task 1: Data Wrangling**<br>*(Days 1 - 10 \| 10 Days)* | Data Cleaning Script | [Projects/Task1/main.py](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task1/main.py) |
| | Cleaned Dataset | [Projects/Task1/Cleaned_Sales_Dataset.csv](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task1/Cleaned_Sales_Dataset.csv) |
| **Task 2: SQLite & SQL Setup**<br>*(Days 11 - 24 \| 14 Days)* | SQLite Ingestion Script | [Projects/Task2/main.py](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task2/main.py) |
| | KPI SQL Script | [Projects/Task2/SQL_Queries.sql](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task2/SQL_Queries.sql) |
| | SQL Console Log | [Projects/Task2/SQL_Results.txt](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task2/SQL_Results.txt) |
| **Task 3: Segmentation & BI**<br>*(Days 25 - 36 \| 12 Days)* | Segmentation Script | [Projects/Task3/main.py](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task3/main.py) |
| | SQLite Database File | [Projects/Task3/sales_analysis.db](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task3/sales_analysis.db) |
| | Power BI CSV Outputs | [Projects/Task3/PowerBI_Sales_Fact.csv](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task3/PowerBI_Sales_Fact.csv) |
| **Task 4: Statistical Validation**<br>*(Days 37 - 52 \| 16 Days)* | SciPy Script | [Projects/Task4/run_hypothesis_testing.py](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task4/run_hypothesis_testing.py) |
| | Statistical Outputs | [Projects/Task4/statistical_results.txt](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Projects/Task4/statistical_results.txt) |
| | Presentation Deck | [Assets/Presentation/Capstone_Presentation.pptx](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Assets/Presentation/Capstone_Presentation.pptx) |
| **Task 5: Portfolio Finalization**<br>*(Days 53 - 60 \| 8 Days)* | Root README | [README.md](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/README.md) |
| | Web Portfolio | [Website/index.html](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Website/index.html) |
| | Recruiter Review | [Documentation/Recruiter_Review.md](file:///c:/Users/cadet/Desktop/internship/Task_5/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Documentation/Recruiter_Review.md) |

---

## 🛠️ 2. Core Methodologies

### A. Data Cleaning Rules (Task 1)
* **Duplicate Filter**: Programmatically identified and dropped complete duplicate rows.
* **Age Outliers**: Restressed customer age fields to a realistic `18 – 100` range, capping values outside these bounds.
* **Feature Extraction**: Extracted temporal properties (`Order_Year`, `Order_Month`, `Order_DayOfWeek`) and binned ages into four categories (`18-25`, `26-35`, `36-50`, `51-65`).

### B. Relational Schema & Custom Views (Task 2)
The dataset was structured into a relational database model in SQLite:
* `sales`: Primary fact table containing transaction records.
* `customer_segments`: Table mapping customers to their value-scoring groups.
* Database indexes were created on `Customer_ID` and `Order_Date` to optimize join query speeds.

### C. Segmentation Modeling (Task 3)
* **Frequency Score**: Counts transactions per customer.
* **Monetary Score**: Sums total sales amount per customer.
* **Composite Score**: Integrates both scores to segment customers into `High`, `Medium`, and `Low Value` categories.
* **DAX Formulas**:
  * $AOV = \frac{\text{Total Revenue}}{\text{Total Orders}}$
  * $CLV = \frac{\text{Total Revenue}}{\text{Unique Customers}}$

### D. Hypothesis Testing Framework (Task 4)
All statistical hypothesis tests were evaluated at a **95% Confidence Level ($\alpha = 0.05$)**:

1. **Independent Two-Sample T-Test**: Comparing transaction size means between genders.
   * *Formula*: $t = \frac{\bar{X}_1 - \bar{X}_2}{\sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}}$
   * *Result*: $p = 0.4954$ (Not significant, spending habits are uniform across gender).

2. **One-Way ANOVA**: Comparing transaction size means across age groups.
   * *Formula*: $F = \frac{\text{Between-group variance}}{\text{Within-group variance}}$
   * *Result*: $p = 0.7864$ (Not significant, spending habits are uniform across age groups).

3. **Chi-Square Test of Independence**: Testing association between gender and category choice.
   * *Formula*: $\chi^2 = \sum \frac{(O - E)^2}{E}$
   * *Result*: $p = 0.0588$ (Not significant, product preferences are gender-independent).

4. **Pearson Correlation Coefficient**: Testing linear relationship between age and sales value.
   * *Formula*: $r = \frac{\sum(x - \bar{x})(y - \bar{y})}{\sqrt{\sum(x - \bar{x})^2 \sum(y - \bar{y})^2}}$
   * *Result*: $r = 0.0013, p = 0.9674$ (No linear correlation between age and transaction value).

---

## 📈 3. Platform Performance Scorecard

The table below summarizes the key performance metrics computed from the dataset:

| KPI | Calculated value | Business Interpretation |
| :--- | :--- | :--- |
| **Total Revenue** | ₹139,399,439.65 | Overall platform gross sales value. |
| **Total Orders** | 992 | Total volume of transactions processed. |
| **Unique Customers** | 947 | Total count of individual buyers. |
| **Average Order Value (AOV)** | ₹139,399.44 | Average gross basket size per order. |
| **Customer Lifetime Value (CLV)**| ₹147,201.10 | Average revenue generated per customer. |
| **Customer Retention Rate** | 4.0% | Percentage of customers returning for $\ge 2$ purchases. |
| **Top Category Share** | 36.43% (Electronics) | Primary revenue category (₹50.8M). |
| **Top Regional Market** | ₹19.3M (Patna) | Leading city by sales value (135 orders). |
