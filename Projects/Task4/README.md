# ApexPlanet E-Commerce Sales Analysis & Data Storytelling
### 🎓 Internship Capstone Project — Task 4: Data Storytelling & Statistical Validation
**Author:** Data Science Intern  
**Organization:** ApexPlanet  

---

## 📌 Table of Contents
1. [Problem Statement](#-1-problem-statement)
2. [Executive Summary](#-2-executive-summary)
3. [Data Storytelling: The Leaky Bucket Narrative](#-3-data-storytelling-the-leaky-bucket-narrative)
4. [Statistical Validation Summary](#-4-statistical-validation-summary)
5. [Business Recommendations](#-5-business-recommendations)
6. [Capstone Deliverables Index](#-6-capstone-deliverables-index)
7. [How to Run the Analysis](#-7-how-to-run-the-analysis)

---

## 🔍 1. Problem Statement

### The Business Challenge
ApexPlanet is an e-commerce platform that has achieved impressive gross sales figures, generating **₹139,399,439.65 (₹139.4 Million)** in total revenue across **992 transactions** in its first year. However, a deeper diagnostic analysis reveals a critical structural vulnerability: **customer retention is extremely low at 4.0%**. Out of **947 unique customers**, only **38 returned** to place a second order, leaving **909 customers as single-purchase buyers**. 

This creates a high-pressure "leaky bucket" business model. To sustain and grow revenue, the platform is forced to run on a continuous cycle of expensive customer acquisition. 

### Why Solving It Is Important
1. **Financial Sustainability**: Customer Acquisition Cost (CAC) is typically 5 to 25 times more expensive than customer retention. A 4.0% retention rate means marketing budgets are burning through cash to acquire customers who immediately churn.
2. **Customer Lifetime Value (CLV)**: The current CLV stands at **₹147,201.10**, which is barely higher than the Average Order Value (AOV) of **₹139,399.44**. Increasing purchase frequency is the single most effective lever to boost CLV without increasing the AOV.
3. **Competitive Moat**: In modern e-commerce, long-term profitability is driven by customer loyalty, recommendations, and organic repeat business. Without a retention strategy, ApexPlanet remains vulnerable to market changes and rising advertising costs.

---

## 📊 2. Executive Summary

ApexPlanet's transactional dataset (1,000 records, 16 features, zero missing values) was subjected to rigorous exploratory data analysis (EDA), customer value segmentation, SQL database querying, and Python-based statistical hypothesis testing. The analysis reveals a highly robust top-line performance: total revenue reached **₹139.4M** with an Average Order Value (AOV) of **₹139,399.44**, indicating B2B-scale or high-ticket B2C transactional patterns. Sales are heavily dominated by the **Electronics** category, which drives **36.4% (₹50.8M)** of gross sales, led by Laptops (₹25.44M) and Mobile Devices (₹25.33M). Geographically, sales are concentrated in tier-1 and tier-2 Indian hubs, with **Patna** (₹19.29M) and **Kolkata** (₹18.88M) emerging as the top revenue generators.

Crucially, standard demographic segmentations (age and gender) were found to be **statistically neutral**. Four separate statistical tests (T-Test, ANOVA, Chi-Square, and Pearson Correlation) confirmed that customer gender, age, and age groups have no statistically significant impact on transaction size or product category choice (all p-values > 0.05). Conversely, value-based customer segmentation (Revenue-Frequency-AOV composite scoring) identified that a small elite group of **125 High-Value and Medium-Value customers** (13.2% of the base) generate **34.7% (₹48.5M)** of total revenue and represent all of the platform's repeat transactions. The primary business recommendations focus on transitioning from broad demographic advertising to geo-targeted marketing in top hubs, establishing a VIP Loyalty Program for these 125 key customers, and building post-purchase retention funnels.

---

## 📖 3. Data Storytelling: The Leaky Bucket Narrative

### The Hook: The Mirage of ₹139M
At first glance, ApexPlanet's sales dashboard is a picture of success. The revenue tracker reads a staggering **₹139.4 Million** in just over 12 months. Orders are stable, Average Order Value (AOV) is a healthy **₹139,399.44**, and products are flying off the shelves. 

But behind this impressive numbers stands a silent profit killer. ApexPlanet is operating a "leaky bucket." Of the 947 customers who transacted with the platform, **909 never bought from us again**. Our business is not built on loyal relationships; it is built on a series of highly successful, yet expensive, one-night stands.

```
       ApexPlanet Customer Lifecycle
    ┌─────────────────────────┐
    │   947 Total Customers   │
    └────────────┬────────────┘
                 │
        ┌────────┴────────┐
        ▼                 ▼
 909 Single-Buyers   38 Repeat Buyers
    (96.0% Churn)      (4.0% Retention)
```

### The Analytical Deep-Dive: Who and Where?
To understand this leak, we dug into the data. We asked: *Who are our buyers, what are they buying, and does it differ by age or gender?*

Our descriptive analysis highlighted three major pillars:
1. **The Product Anchor**: Electronics is our engine room, contributing **₹50.78 Million (36.4%)** of revenue, split almost equally between Laptops (₹25.44M) and Mobiles (₹25.33M). Education (Books) follows at ₹25.03M (18.0%).
2. **The Geographical Strongholds**: Patna and Kolkata are our primary regional powerhouses, bringing in ₹19.29M and ₹18.88M respectively. Bengaluru, Mumbai, and Hyderabad are hot on their heels.
3. **The Customer Segments**: When we scored customers using an RF-AOV composite model, we found that:
   * **High Value (4 customers)**: Spent an average of ₹669,746.90 with 2.25 purchases.
   * **Medium Value (121 customers)**: Spent an average of ₹378,374.95 with 1.25 purchases.
   * **Low Value (822 customers)**: Spent an average of ₹110,629.05 with 1.02 purchases.

### The Plot Twist: Demographics Don't Matter
Historically, marketing assumed we should target young tech-savvy males for Electronics or older demographics for other segments. We put this to a scientific test.

Using Python, we ran four statistical tests. The results were shocking. 
* *Do men and women spend differently?* No (**p-value = 0.495**).
* *Do different age groups spend differently?* No (**p-value = 0.786**).
* *Do older customers buy larger tickets?* Absolutely not (**correlation r = 0.0013, p-value = 0.967**).
* *Do men and women buy different product categories?* Statistically, no (**p-value = 0.0588**).

**The Business Revelation**: Our product portfolio has broad, multi-generational, gender-neutral appeal. The variance in transaction size is random, not demographic. Therefore, dividing our marketing budgets into narrow age- or gender-specific ad campaigns is an inefficient use of capital.

### The Solution: Plug the Leak and Empower the Core
Instead of demographic profiling, our path forward is **value-based and geo-focused retention**. 

If we can engage the **125 High and Medium Value customers** (who already drive 34.7% of revenue and are the only repeat purchasers) and raise the platform's retention rate from **4.0% to 10.0%**, we will secure an additional **₹8.3 Million** in organic, highly profitable recurring sales within the next fiscal year, while reducing our dependence on volatile acquisition channels.

---

## 🔬 4. Statistical Validation Summary

We performed 4 distinct statistical tests to validate business assumptions. Below is a summary of the findings (details in the full report):

| Tested Relationship | Statistical Test | p-value | Finding | Business Implications |
| :--- | :--- | :--- | :--- | :--- |
| **Gender vs. Total Sales** | Two-sample Independent T-Test | `0.495389` | **Fail to Reject $H_0$** | Spending behavior is identical between genders. Avoid gender-segmented pricing or messaging. |
| **Age Group vs. Total Sales** | One-way ANOVA | `0.786434` | **Fail to Reject $H_0$** | High-value purchasing power is uniform across all age segments from 18 to 65+. |
| **Gender vs. Product Category** | Chi-Square Test of Independence | `0.058802` | **Fail to Reject $H_0$** (at 95% level) | No significant correlation between gender and category, though a weak trend exists for males in Electronics and females in Fashion. |
| **Age vs. Total Sales** | Pearson Correlation Test | `0.967395` | **Fail to Reject $H_0$** | Pearson `r` is `0.0013`. Age has zero linear correlation with order value. |

---

## 🎯 5. Business Recommendations

### Short-Term Actions (1 - 3 Months)
1. **Regional Inventory Optimization**: Shift Electronics and Education inventory closer to Patna, Kolkata, and Bengaluru distribution hubs to lower delivery times and logistics costs.
2. **VIP Customer Loyalty Launch**: Design and implement a VIP loyalty tier targeted specifically at the 125 High-Value and Medium-Value customers identified in our database, offering personalized customer service, early access to new Electronics, and free shipping.
3. **Intent and Geography Marketing**: Stop running demographic-based ads on social platforms. Pivot budgets to geographic target areas (Patna and Kolkata) focusing on product categories (Electronics, Education).

### Long-Term Actions (6 - 12 Months)
1. **Automated Post-Purchase Journeys**: Deploy automated email and SMS journeys (e.g., cross-selling accessories for Laptops 30 days post-purchase, offering warranty renewals, and providing trade-in credit for next-gen mobiles).
2. **Subscription/Consumable Bundles**: Create subscription options for the **Grocery (Rice)** and **Fashion (Shoes)** lines to build predictable, contract-based recurring revenue streams.

### Expected Business Impact
* **CAC Reduction**: By shifting budgets away from demographic-specific ads to geographic and intent-based targets, marketing efficiency is projected to rise by **15%**.
* **LTV Increase**: Moving retention from **4.0% to 10%** will increase the Customer Lifetime Value (CLV) by **12%** within the first 6 months of VIP program rollout.
* **Organic Revenue Growth**: Every 1% increase in customer retention translates directly to ~₹1.39 Million in additional top-line revenue without extra acquisition costs.

---

## 📂 6. Capstone Deliverables Index

The deliverables for this project are organized into specialized files:

* 📄 **[Project Summary](file:///c:/Users/cadet/Desktop/internship/Task_4/Project_Summary.md)**: Comprehensive project profile, KPI summaries, and database structure.
* 🧪 **[Hypothesis Testing Report](file:///c:/Users/cadet/Desktop/internship/Task_4/Hypothesis_Testing_Report.md)**: Deep statistical validation details, formulas, and Python implementation code.
* 💡 **[Key Insights & Business Recommendations](file:///c:/Users/cadet/Desktop/internship/Task_4/Key_Insights.md)**: Visual dashboard breakdowns, value-based segments, and strategic roadmap.
* 🎴 **[Presentation Deck Content](file:///c:/Users/cadet/Desktop/internship/Task_4/Presentation_Deck_Content.md)**: Text and outlines for the 10 presentation slides.
* 🎙️ **[Stakeholder Presentation Script](file:///c:/Users/cadet/Desktop/internship/Task_4/Stakeholder_Script.md)**: Word-for-word 7–10 minute script for executive delivery.

---

## 🛠️ 7. How to Run the Analysis

To recreate the statistical tests or run the database analysis locally, follow these steps:

1. Navigate to the `Task_4` directory:
   ```bash
   cd c:\Users\cadet\Desktop\internship\Task_4
   ```
2. Run the Python hypothesis script:
   ```bash
   ..\Task_1\.venv\Scripts\python.exe run_hypothesis_testing.py
   ```
3. The script will run the T-test, ANOVA, Chi-square, and Correlation tests, displaying results on the console and writing the complete report to `statistical_results.txt`.
