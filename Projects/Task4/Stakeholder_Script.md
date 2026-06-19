# Stakeholder Presentation Script
### 🎓 Internship Capstone Project — Task 4
**Document Purpose**: Word-for-word presentation script designed for a 7–10 minute executive presentation or capstone defense. 

*Estimated Word Count: ~1,200 words*  
*Target Duration: 8 minutes*  
*Tone: Professional, authoritative, data-driven, and strategic*

---

## 🎙️ Slide-by-Slide Presentation Script

### Slide 1: Title & Project Launch (Timing: 0:00 - 0:30 | Duration: 30s)
**[Speaker Notes]**  
"Good morning, members of the leadership team and advisors. Thank you for joining me today for the defense of my capstone project: *Driving Growth through Data: Customer Retention and Market Performance Analysis at ApexPlanet*. 

Over the course of this internship, my goal was to analyze our e-commerce transaction pipeline, evaluate our primary revenue drivers, and apply rigorous statistical methods to help optimize our growth strategy. In this presentation, I will show you that while our top-line numbers paint a picture of massive success, a deep dive into customer behavior reveals a critical growth challenge—and a multi-million rupee opportunity. Let’s dive in."

*Transition: "First, let's look at the core business challenge we are facing today."*

---

### Slide 2: The Business Challenge: Customer Retention (Timing: 0:30 - 1:15 | Duration: 45s)
**[Speaker Notes]**  
"Let’s start with the good news: ApexPlanet generated an impressive **₹139.4 Million** in gross revenue in its first year, across **992 transactions**, with an exceptionally high Average Order Value of **₹139,399.44**. 

However, as analysts, we must look past top-line metrics. When we examine customer behavior, we discover a critical issue: our customer retention rate is only **4.0%**. Out of **947 unique customers**, **909 purchased once and never returned**. 

This is the classic 'leaky bucket' problem. Our revenue growth is currently driven almost entirely by continuous, expensive customer acquisition. If acquisition costs rise or ad performance drops, our business model faces immediate pressure. To make ApexPlanet sustainable, we must shift our focus from acquiring one-off transactional buyers to retaining high-value repeat customers."

*Transition: "To diagnose this retention issue, let's review how we structured and validated our dataset."*

---

### Slide 3: Dataset Overview & Relational Architecture (Timing: 1:15 - 2:00 | Duration: 45s)
**[Speaker Notes]**  
"To solve this, we started by cleaning and profiling the transactional dataset. We analyzed **1,000 rows** of transaction records spanning January 2025 to January 2026. The data was structured and cleaned to ensure zero missing values and zero duplicate rows. 

To enable enterprise-grade analytics, we migrated this data into an SQLite relational database. We normalized the flat sheet into two primary tables: a `sales` fact table containing transaction-level data, and a `customer_segments` dimension table. 

This relational setup allowed us to execute highly optimized SQL queries to analyze monthly revenue trends, customer lifetime value, and demographic performance, which formed the foundation for our business recommendations."

*Transition: "Now, let’s explore what the queries revealed about our core revenue engines."*

---

### Slide 4: Key Findings: Where the Revenue Flows (Timing: 2:00 - 2:45 | Duration: 45s)
**[Speaker Notes]**  
"When we analyze where our revenue is coming from, three clear patterns emerge. 

First, our category sales are heavily dominated by **Electronics**, which accounts for **36.4%** of our total revenue, bringing in **₹50.8 Million**. This vertical is driven entirely by two products: **Laptops**, which generated ₹25.44 Million, and **Mobiles**, which generated ₹25.33 Million. 

Second, our sales are highly geographic. Just two cities—**Patna** at ₹19.29 Million and **Kolkata** at ₹18.88 Million—are our top revenue hubs, followed closely by Bengaluru and Mumbai. 

Third, our sales trend remains steady throughout the year, peaking in **March** at **₹13.06 Million**, indicating consistent, year-round demand."

*Transition: "To understand who is buying these products, we grouped our customers using value-based segmentation."*

---

### Slide 5: Visual Insights: Customer Value Segmentation (Timing: 2:45 - 3:45 | Duration: 60s)
**[Speaker Notes]**  
"Instead of relying on simple demographic averages, we performed a composite **RF-AOV value segmentation**. We scored customers based on their revenue, transaction frequency, and Average Order Value, dividing them into Low, Medium, and High-value groups.

The results are highly revealing. **Low-Value customers** make up **86.8%** of our customer base and represent the bulk of our revenue in absolute terms, but they are strictly one-time buyers, averaging just 1.02 purchases. 

In contrast, our **Medium and High-Value customers** make up just **13.2% of our customer base (125 customers)**, but they generate **34.7% of our total revenue**—nearly ₹48.5 Million. More importantly, these segments represent all of the repeat purchases on the platform. This group is the true core of ApexPlanet."

*Transition: "A common assumption in marketing is that we should segment these buyers by age and gender. Let's look at the statistical validation of that assumption."*

---

### Slide 6: Statistical Validation: Mythbusting Demographics (Timing: 3:45 - 5:00 | Duration: 75s)
**[Speaker Notes]**  
"To test whether we should spend marketing dollars targeting specific genders or age groups, we ran four statistical tests in Python.

First, we compared male and female spending using an **Independent T-Test**. With a **p-value of 0.495**, we fail to reject the null hypothesis. Spending is statistically identical between genders. 

Second, we ran a **One-Way ANOVA** to see if transaction values differed across age groups. The **p-value was 0.786**, indicating no meaningful difference. 

Third, we ran a **Pearson Correlation Test** between customer age and total sales. The correlation coefficient is **0.0013** with a **p-value of 0.967**, meaning age has zero linear relationship with order size.

Finally, we ran a **Chi-Square Test** on gender vs. product category. At a **p-value of 0.0588**, it is technically non-significant at the 95% level, though it shows a slight directional trend of males leaning toward Electronics and females toward Fashion.

**The Business Value of these results is clear**: Our customer base has a broad, universal appeal. Segmenting marketing spend by age or gender is an inefficient use of capital. Instead, we should target customers based on **behavior and geography**."

*Transition: "Based on these findings, we have developed a clear action plan. Let’s start with our short-term recommendations."*

---

### Slide 7: Actionable Recommendations: Short-Term Blueprint (Timing: 5:00 - 5:45 | Duration: 45s)
**[Speaker Notes]**  
"In the next 1 to 3 months, we recommend three immediate, tactical actions. 

First, launch a **VIP Loyalty Program** targeted directly at the 125 High-Value and Medium-Value customers. By offering them priority customer support, bundle deals, and early access to new Electronics, we can lock in our most profitable customer relationships.

Second, **Optimize Regional Inventory**. Since Patna and Kolkata are our primary revenue hubs, we should pre-position our Laptop and Mobile inventory in fulfillment centers nearest to these regions. This will reduce shipping times, lower logistics costs, and improve customer satisfaction.

Third, **Streamline Marketing Ad Spend**. Stop running demographic-based ad splits. Reallocate those budgets to intent-based search campaigns for premium electronics, geolocated specifically in Patna, Kolkata, and Bengaluru."

*Transition: "These short-term adjustments will stabilize the core. Next, let’s look at the long-term roadmap."*

---

## Slide 8: Strategic Growth: Long-Term Retention (Timing: 5:45 - 6:30 | Duration: 45s)
**[Speaker Notes]**  
"Over the next 6 to 12 months, we must address the retention leak directly by building post-purchase customer journeys. 

We recommend implementing **automated email and SMS engagement funnels**. For example, 30 days after a customer purchases a laptop, we should trigger cross-selling campaigns for matching accessories. At 180 days, we offer extended warranty upgrades. And at 12 months, we trigger a high-value trade-in offer for next-generation devices. 

Additionally, we should introduce subscription models for consumable items, like our Grocery line, and establish certified refurbished trade-in loops. This systematically turns single-purchase buyers into lifetime customers."

*Transition: "What does this mean for our bottom line? Let's look at the projected financial impact."*

---

### Slide 9: Business Impact Projections (Timing: 6:30 - 7:15 | Duration: 45s)
**[Speaker Notes]**  
"By implementing this value-based retention strategy, we project three major business outcomes over the next fiscal year.

First, by raising our customer retention rate from **4.0% to 10.0%**, we will generate an estimated **₹8.3 Million in organic, high-margin recurring sales**—achieved with virtually zero additional customer acquisition cost.

Second, by eliminating demographic ad fragmentation and focusing on geolocated, intent-based search campaigns, we expect to reduce our overall Customer Acquisition Cost by **15%**.

Third, as purchase frequency rises among our Medium-Value segments, our average Customer Lifetime Value is projected to grow by **12%**, from ₹147,201 to approximately ₹165,000."

*Transition: "Let's summarize the key takeaways of this capstone project."*

---

### Slide 10: Conclusion & Future Scope (Timing: 7:15 - 8:00 | Duration: 45s)
**[Speaker Notes]**  
"In conclusion, this capstone project demonstrates that e-commerce growth is not just about raw customer acquisition. By identifying the customer retention leak, debunked demographic stereotypes through rigorous statistical validation, and mapped out a value-based customer journey, we have built a clear roadmap to double-digit efficiency gains.

As we look to the future, the next steps are to integrate these customer segments directly into our Power BI dashboard for real-time tracking, explore machine learning-based product recommendation engines at checkout, and continuously monitor the gender-category trend.

Thank you for your time. I am now open to any questions you may have."
