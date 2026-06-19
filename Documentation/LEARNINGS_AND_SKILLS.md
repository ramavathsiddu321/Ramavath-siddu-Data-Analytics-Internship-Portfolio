# Internship Learnings and Technical Skills Inventory
### 🎓 Portfolio Component: Professional Skill Mapping & Applied Competencies

---

## 🛠️ 1. Technical Skills

The table below maps the technical core competencies developed and applied throughout the internship:

| Skill | Tools Used | Project Context & Application | Proficiency level |
| :--- | :--- | :--- | :--- |
| **Python Programming** | Python 3.9+ | Wrote data cleaning modules, created statistical testing scripts, and automated PPTX slide creation. | Advanced |
| **Data Cleaning** | Pandas, NumPy | Programmed duplicate filters, parsed text to dates, handled outliers, and binned age metrics. | Advanced |
| **Exploratory Data Analysis (EDA)** | Matplotlib, Seaborn | Analyzed value frequencies, constructed scatter plots, pairplots, and correlation heatmaps. | Advanced |
| **Database Engineering** | SQLite 3, SQL | Normailised datasets into tables, created database indexes, structured custom views, and calculated KPI metrics. | Intermediate |
| **Power BI & DAX** | Power BI Desktop | Constructed relational data models, built customer value scores using DAX measures, and structured dashboard designs. | Intermediate |
| **Statistical Analysis** | SciPy (Stats module) | Formulated and executed Parametric (T-test, ANOVA) and Non-Parametric (Chi-Square) tests to validate customer trends. | Advanced |
| **Dashboard Design** | Power BI | Applied design choices, structured UX drill-downs, and built KPI card layouts. | Intermediate |
| **Data Storytelling** | Markdown, PowerPoint | Translated statistical summaries and BI dashboards into executive summaries and slide decks. | Advanced |

---

## 💡 Detailed Technical Application & Learning Outcomes

### A. Data Science & Wrangling (Python, Pandas, NumPy)
* **Wrangling Pipeline**: Moved from ad-hoc analysis to a structured pipeline. Leveraged vectorized functions in Pandas (`pd.to_datetime`, `pd.cut`, and logic operations) to speed up cleaning.
* **Outlier Capping**: Handled outlier data by capping the maximum age range to 100, which helped preserve transaction records without distorting demographic analyses.

### B. Relational Data Engineering (SQL, SQLite)
* **SQL Querying**: Used SQL functions like `SUM`, `COUNT`, `AVG`, and grouping logic to calculate key metrics, improving query performance compared to raw file loading.
* **Schema Design**: Learned how to define database schemas and views to support clean business reporting.

### C. Interactive BI Architecture (Power BI, DAX)
* **Relational Modelling**: Formulated a star-schema within Power BI Desktop, connecting transaction records with custom customer segment tables.
* **DAX Scripting**: Wrote DAX measures to track KPIs, including:
  ```dax
  Average Order Value (AOV) = SUM(sales[Total_Sales]) / COUNT(sales[Order_ID])
  Customer Lifetime Value (CLV) = SUM(sales[Total_Sales]) / DISTINCTCOUNT(sales[Customer_ID])
  ```
* **Segmentation Modeling**: Computed custom segment scores to group customers into value tiers.

### D. Advanced Statistical Modeling (SciPy, Stats)
* **Hypothesis Formulations**: Formulated hypotheses, set significance thresholds ($\alpha = 0.05$), and selected the right tests (ANOVA, t-test, Chi-square, Pearson correlation).
* **Demographic Validation**: Reached a key business conclusion by proving that gender and age groups have no statistically significant difference on spending patterns, saving budget on unnecessary market segmentation.

---

## 👥 2. Soft Skills & Business Competencies

Data analytics is not just about crunching numbers; it is about translating analysis into strategic decisions. Below are the key soft skills developed during the internship:

### 🧩 Problem Solving & Analytical Thinking
* **Application**: Translated raw transactional questions into measurable metrics. Addressed anomalies like age outliers and low repeat rates with data-driven recommendations.
* **Outcome**: Shifted focus from simple metrics to behavioral insights like purchase frequency and customer segments.

### 🗣️ Business Communication & Stakeholder Reporting
* **Application**: Drafted reports and executive summaries that explain statistical concepts in clear business terms.
* **Outcome**: Enabled stakeholders to understand that p-values > 0.05 mean their demographic spending is balanced, which helps streamline their marketing strategies.

### 🎭 Presentation Skills & Scripting
* **Application**: Designed a complete, structured presentation deck and wrote a professional 3–5 minute script to explain the project findings.
* **Outcome**: Built confidence in presenting technical analysis to executive leadership.

### 🤝 Stakeholder Relationship Management
* **Application**: Analyzed data from a stakeholder's perspective, focusing on recommendations that improve margins and customer retention.
* **Outcome**: Provided actionable recommendations, such as introducing a customer loyalty program to address the 4% retention rate.
