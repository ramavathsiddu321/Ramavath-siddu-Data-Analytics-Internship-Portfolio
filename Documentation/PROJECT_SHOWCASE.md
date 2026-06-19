# E-Commerce Data Analytics: Capstone Project Showcase
### 🎓 Portfolio Component: Recruiter-Friendly Task Breakdown & Deliverables

---

## 🔍 Task 1: Data Cleaning & Exploratory Data Analysis (EDA)

### 📌 Problem Statement
ApexPlanet’s raw transaction logs were stored in an unformatted Excel sheet. The data suffered from data-type mismatches, duplicates, and impossible demographic values (such as customer ages exceeding 100). The goal was to establish a programmatic cleaning script and profile the customer base.

### 🛠️ Technical Approach
* **Data Cleansing**: Used Pandas to drop duplicates and cast transaction IDs to strings.
* **Feature Extraction**: Extracted `Order_Year`, `Order_Month`, and `Order_DayOfWeek` from the order date.
* **Outlier Capping**: Capped high customer age values at `100` to prevent data skewing.
* **Age Binning**: Categorized customers into age brackets (`18-25`, `26-35`, `36-50`, `51-65`).
* **Visual Profiling**: Generated distributions, box plots, and correlation matrices in Matplotlib and Seaborn.

### 🧰 Tools & Libraries
* **Python**, **Pandas**, **NumPy**, **Matplotlib**, **Seaborn**, **OpenPyXL**

### 📊 Results & Artifacts
* Cleaned 1,000 transactions to 992 valid records.
* Discovered a highly uniform age and gender distribution across transaction frequencies.
* **Visualizations Generated**:
  * [Univariate Histograms (Age/Price)](file:///c:/Users/cadet/Desktop/internship/Task_5/Siddu-Ramavath-Data-Analytics-Internship-Portfolio/Assets/Images/Univariate_Histograms.png)
  * [Correlation Matrix](file:///c:/Users/cadet/Desktop/internship/Task_5/Siddu-Ramavath-Data-Analytics-Internship-Portfolio/Assets/Images/Correlation_Heatmap.png)

---

## 🗄️ Task 2: Business Intelligence Dashboard Development (SQL Setup)

### 📌 Problem Statement
To scale operations, the flat CSV data needed to be modeled into a relational database. The goal was to build a database schema in SQLite, write complex queries to extract key transaction metrics, and draft dashboard layouts.

### 🛠️ Technical Approach
* **Relational Schema**: Ingested cleaned sales data into an SQLite database (`sales_analysis.db`).
* **KPI Scripting**: Wrote SQL queries to calculate business metrics:
  * Total Gross Revenue (₹139.4M)
  * Total Transactions (992)
  * Average Order Value (AOV) (₹139,399.44)
  * Unique Customers (947)
* **Aggregation**: Queried sales volumes by city, month-over-month trends, and product performance.

### 🧰 Tools & Libraries
* **SQLite 3**, **SQL Command Line**, **Python sqlite3**

### 📊 Results & Artifacts
* Normalized database model that executes queries rapidly.
* Defined standard views for transaction and city-level performance.
* **SQL Deliverables**:
  * [SQL Queries Script](file:///c:/Users/cadet/Desktop/internship/Task_5/Siddu-Ramavath-Data-Analytics-Internship-Portfolio/Task_2/SQL_Queries.sql)
  * [SQL Results Output](file:///c:/Users/cadet/Desktop/internship/Task_5/Siddu-Ramavath-Data-Analytics-Internship-Portfolio/Task_2/SQL_Results.txt)

---

## 🎯 Task 3: Deep-Dive Analysis & Interactive Dashboarding (Power BI)

### 📌 Problem Statement
Descriptive metrics only show high-level numbers. The business needed to understand customer lifetime value, segment customers by behavior, and interact with the data in real-time to optimize campaigns.

### 🛠️ Technical Approach
* **Composite Segmentation Scoring**: Designed a value-scoring system based on Frequency (number of orders) and Value (total sales amount) metrics in Python and Power BI.
* **Value Classification**: Segmented the customer base into `High`, `Medium`, and `Low Value` customers.
* **Relational Modelling**: Modeled data in Power BI and wrote DAX measures to calculate AOV and customer lifetime value.
* **Dashboard Design**: Built an interactive multi-page dashboard detailing monthly revenue trends, category shares, customer segments, and regional sales maps.

### 🧰 Tools & Libraries
* **Power BI Desktop**, **DAX Scripting**, **Python (pandas/matplotlib)**

### 📊 Results & Artifacts
* Identified that High-Value customers represent **4.0% of the customer base** but drive consistent repeat purchases.
* Visualized that **Electronics** dominates the platform with **₹50.8M (36.4% share)**.
* **Power BI Visuals**:
  * [Monthly Revenue Trend](file:///c:/Users/cadet/Desktop/internship/Task_5/Siddu-Ramavath-Data-Analytics-Internship-Portfolio/Assets/Images/Monthly_Revenue_Trend.png)
  * [Customer Segment Breakdown](file:///c:/Users/cadet/Desktop/internship/Task_5/Siddu-Ramavath-Data-Analytics-Internship-Portfolio/Assets/Images/Customer_Segmentation.png)
  * [Revenue by City](file:///c:/Users/cadet/Desktop/internship/Task_5/Siddu-Ramavath-Data-Analytics-Internship-Portfolio/Assets/Images/Revenue_By_City.png)

---

## 🧪 Task 4: Data Storytelling & Statistical Validation

### 📌 Problem Statement
Observed demographic variations (like a higher average transaction value for Males or differences across age groups) could be random noise. Before making decisions based on these metrics, we needed to statistically validate whether these demographic patterns were meaningful.

### 🛠️ Technical Approach
* **Hypothesis Formulation**: Defined null ($H_0$) and alternative ($H_1$) hypotheses at a **95% confidence level ($\alpha=0.05$)**.
* **Statistical Inferences**:
  * Run **Independent Two-Sample T-Test** to compare mean sales between Male and Female customers.
  * Run **One-Way ANOVA** to compare mean sales across binned age brackets.
  * Run **Chi-Square Test of Independence** to test the relationship between gender and category choice.
  * Calculated **Pearson Correlation Coefficient** to test the linear relationship between customer age and spending.
* **Communication Design**: Wrote an executive slide deck and stakeholder pitch script.

### 🧰 Tools & Libraries
* **Python**, **SciPy (scipy.stats)**, **PowerPoint (python-pptx)**, **Markdown**

### 📊 Results & Artifacts
* **Key Finding**: All p-values exceeded 0.05, meaning we failed to reject the null hypotheses. Customer spending and category preferences are statistically uniform across age and gender.
* This finding saved the company budget by preventing unnecessary investment in complex, demographic-segregated marketing campaigns.
* **Storytelling Assets**:
  * [Statistical Validation Report](file:///c:/Users/cadet/Desktop/internship/Task_5/Siddu-Ramavath-Data-Analytics-Internship-Portfolio/Task_4/Hypothesis_Testing_Report.md)
  * [Stakeholder Walkthrough Script](file:///c:/Users/cadet/Desktop/internship/Task_5/Siddu-Ramavath-Data-Analytics-Internship-Portfolio/Task_4/Stakeholder_Script.md)
  * [Presentation Deck Outline](file:///c:/Users/cadet/Desktop/internship/Task_5/Siddu-Ramavath-Data-Analytics-Internship-Portfolio/Task_4/Presentation_Deck_Content.md)
