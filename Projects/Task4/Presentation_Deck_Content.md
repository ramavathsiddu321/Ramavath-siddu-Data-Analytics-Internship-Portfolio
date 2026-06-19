# Presentation Deck Content — ApexPlanet Sales Analysis
### 🎓 Internship Capstone Project — Task 4
**Document Purpose**: Text, layout designs, visual recommendations, and content structure for a 10-slide executive presentation.

---

## Slide 1: Title & Project Launch
* **Slide Title**: Driving Growth through Data: Customer Retention & Market Performance Analysis
* **Subtitle**: ApexPlanet Internship Capstone Defense — Task 4
* **Visual/Layout Recommendation**: 
  * Dark theme background (Deep Navy `#1E293B` or Slate `#0F172A`).
  * Contrast accent typography in Amber/Gold.
  * Simple, minimalist e-commerce dashboard graphic.
* **Content**:
  * **Presenter**: Data Science Intern
  * **Role**: Business Analyst & Data Storyteller
  * **Date**: June 2026
  * **Organization**: ApexPlanet
* **Core Takeaway**: Synthesis of flat data into multi-million rupee business intelligence, combining SQL, Python modeling, and rigorous statistical tests.

---

## Slide 2: The Business Challenge: Customer Retention
* **Slide Title**: The "Leaky Bucket" Business Model
* **Visual/Layout Recommendation**: 
  * High-contrast split slide. 
  * Left: A visual illustration of a leaky bucket. 
  * Right: Large KPI cards displaying the core problem metrics.
* **Bullet Points**:
  * **Impressive Top-line**: Generated **₹139.4 Million** in gross revenue.
  * **The Hidden Leak**: Overall customer retention rate is an extremely low **4.0%**.
  * **Massive Churn**: **909 out of 947** unique customers made only one transaction and left.
  * **High Acquisition Cost**: Sustainment relies entirely on a continuous, expensive search for new customers.
* **Core Takeaway**: Growth is currently driven by acquisition rather than loyalty. Increasing retention is our single largest organic profit lever.

---

## Slide 3: Dataset Overview & Relational Architecture
* **Slide Title**: Ingesting and Structuring Transactional Data
* **Visual/Layout Recommendation**: 
  * Flow diagram or ERD showing data flowing from raw Excel files to normalized SQL tables.
  * Clean, grey cards for table schemas.
* **Bullet Points**:
  * **Raw Data Profile**: **1,000 transaction records** across 16 columns (Jan 2025 to Jan 2026).
  * **Data Integrity**: Zero null values, zero duplicate rows, and capped age variables (18–100).
  * **Relational Database Schema**: Normalization of the flat spreadsheet into:
    * `sales`: Primary fact table (orders, prices, categories, dates).
    * `customer_segments`: Dim table containing composite value scoring (RF-AOV).
* **Core Takeaway**: A fully cleaned, relational data pipeline serves as the foundation for all query optimizations and downstream calculations.

---

## Slide 4: Key Findings: Where the Revenue Flows
* **Slide Title**: E-Commerce Performance Diagnostics
* **Visual/Layout Recommendation**:
  * Left: 2-color pie chart for Category Revenue Share.
  * Right: Top 3 cities ranked in a bar format.
* **Bullet Points**:
  * **Crown Jewel Category**: **Electronics** contributes **36.4% (₹50.8M)** of gross sales.
  * **Product Drivers**: **Laptops** (₹25.44M) and **Mobiles** (₹25.33M) drive 100% of Electronics revenue.
  * **Geographical Powerhouses**: **Patna** (₹19.29M) and **Kolkata** (₹18.88M) stand as top hubs.
  * **Peak Performance Month**: **March** generated a record **₹13.06M** in monthly sales.
* **Core Takeaway**: Core sales engine is driven by high-ticket Electronics purchased in specific regional hubs.

---

## Slide 5: Visual Insights: Customer Value Segmentation
* **Slide Title**: Targeting the Core 13%: RF-AOV Value Segments
* **Visual/Layout Recommendation**:
  * Visual bar charts comparing customer count vs. revenue contribution (Pareto effect).
  * 3 colored column cards: Low (Red), Medium (Orange), High (Blue).
* **Bullet Points**:
  * **High Value (0.4% customers)**: Average spend of **₹669,746.90** per customer (2.25 purchases).
  * **Medium Value (12.8% customers)**: Average spend of **₹378,374.95** (1.25 purchases).
  * **Low Value (86.8% customers)**: Average spend of **₹110,629.05** (1.02 purchases).
  * **The Core Revenue Engine**: Just **13.2% of our customers** (High + Medium) generate **34.7% (₹48.5M)** of total sales.
* **Core Takeaway**: The elite 125 customers represent our repeat buyers and should be targeted for specialized loyalty campaigns.

---

## Slide 6: Statistical Validation: Mythbusting Demographics
* **Slide Title**: Validating Assumptions: Demographics are Balanced
* **Visual/Layout Recommendation**:
  * Grid of 4 cards representing the 4 tests, each showing the Test Name, P-Value, and Result in a red or green tag.
* **Bullet Points**:
  * **Gender Spending (T-Test)**: **p-value = 0.495** $\rightarrow$ No difference in average order size between genders.
  * **Generational Spending (ANOVA)**: **p-value = 0.786** $\rightarrow$ Average order value is uniform across all age groups.
  * **Age vs. Total Sales (Correlation)**: **p-value = 0.967 (r = 0.0013)** $\rightarrow$ Absolute zero linear correlation between customer age and spending.
  * **Gender vs. Product Preference (Chi-Square)**: **p-value = 0.0588** $\rightarrow$ Gender and category preferences are independent (marginal trend only).
* **Core Takeaway**: Customer behavior is demographic-neutral. Focus marketing spend on geographical and category interest targeting, rather than age- or gender-specific segments.

---

## Slide 7: Actionable Recommendations: Short-Term Blueprint
* **Slide Title**: Plugs for the Leak: Tactical Plan (1-3 Months)
* **Visual/Layout Recommendation**:
  * Timeline graphic or 3 side-by-side execution cards.
* **Bullet Points**:
  * **1. VIP Account Program**: Establish direct-contact support channels and bundle incentives for the 125 High and Medium value customers.
  * **2. Localized Inventory Routing**: Shift Electronics stocks to distribution hubs nearest Patna and Kolkata to guarantee faster shipping.
  * **3. Intent & Geo Ad Spend**: Discontinue demographic ad splits. Reallocate ad spend to geographic keyword campaigns (Patna/Kolkata + Electronics search keywords).
* **Core Takeaway**: Immediate focus centers on protecting high-value customers, lowering shipping times in key regions, and stopping ad spend fragmentation.

---

## Slide 8: Strategic Growth: Long-Term Retention
* **Slide Title**: Maximizing Lifetime Value: Strategic Roadmap (6-12 Months)
* **Visual/Layout Recommendation**:
  * A circular graphic representing the post-purchase customer journey (Acquire $\rightarrow$ Retain $\rightarrow$ Cross-sell $\rightarrow$ Upgrade).
* **Bullet Points**:
  * **Post-Purchase Funnels**: Automated email/SMS tracks triggering accessory upsells (Day 30), insurance (Day 180), and device upgrades (Day 360).
  * **Predictable Subscriptions**: Launch automatic monthly replenishment for the Grocery category (Rice) to establish contract-based revenue.
  * **Trade-in Ecosystem**: Establish a certified refurbished program for electronics to drive trade-in repeat buying cycles.
* **Core Takeaway**: Sustainable long-term growth is achieved by embedding the customer in a cyclical relationship, driving down acquisition costs.

---

## Slide 9: Business Impact Projections
* **Slide Title**: The Financial Return on Retention
* **Visual/Layout Recommendation**:
  * Before-and-after comparison layout showing current state vs. projected state.
* **Bullet Points**:
  * **Retention Growth**: Increasing customer retention from **4.0% to 10%** will generate **+₹8.3M** in organic recurring revenue.
  * **CAC Reduction**: Eliminating ad fragmentation is projected to decrease Customer Acquisition Cost (CAC) by **15%**.
  * **CLV Growth**: Average Customer Lifetime Value (CLV) is expected to grow by **12%** (from ₹147,201 to ~₹165,000).
  * **Profit Margin Boost**: Shift in sales mix toward organic loyalty increases net operating margins.
* **Core Takeaway**: Operational efficiency increases by focusing marketing efforts where actual behavioral value exists.

---

## Slide 10: Conclusion & Future Scope
* **Slide Title**: Building the Future of ApexPlanet E-Commerce
* **Visual/Layout Recommendation**:
  * Clean, dark background (matching Slide 1). 
  * "Future Roadmap" bullet list on the left, "Closing Quote" on the right.
* **Bullet Points**:
  * **Summary**: We successfully diagnosed the "leaky bucket," debunked demographic biases, and mapped a value-based customer journey.
  * **Next Steps**:
    * Integrate real-time Power BI trackers for the new VIP program metrics.
    * Expand database analysis to include customer NPS and shipping speed metrics.
    * Deploy machine learning recommendation systems on the e-commerce checkout page.
* **Core Takeaway**: The path to scale for ApexPlanet is built on data-driven customer loyalty.
