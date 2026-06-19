# Hypothesis Testing & Statistical Validation Report
### 🎓 Internship Capstone Project — Task 4
**Document Purpose**: Standard scientific report detailing Python-based statistical validation on the ApexPlanet sales dataset to verify customer spending behavior and demographics.

---

## 🧪 1. Overview of the Statistical Framework

In data-driven decision making, relying solely on descriptive statistics (like averages and percentages) can lead to cognitive biases. To confirm that observed differences in customer spending are mathematically meaningful and not merely products of random noise, we formulated four critical business hypotheses. 

All tests were evaluated at a standard **95% Confidence Level ($\alpha = 0.05$)**.

---

## 🔬 2. The Statistical Tests

### Test 1: Two-Sample Independent T-Test (Gender vs. Total Sales)

* **Business Question**: Do Male and Female customers spend different amounts on average per transaction?
* **Hypotheses**:
  * **$H_0$ (Null Hypothesis)**: $\mu_{\text{Male}} = \mu_{\text{Female}}$ (The average transaction value is identical between Male and Female customers).
  * **$H_1$ (Alternative Hypothesis)**: $\mu_{\text{Male}} \neq \mu_{\text{Female}}$ (There is a statistically significant difference in average transaction values between Male and Female customers).
* **Test Selection**: A **Two-sample Independent T-Test** is the appropriate choice to compare the means of two independent, continuous groups.
* **Statistical Outputs**:
  * **Male Mean Sales**: ₹141,807.34 (Std Dev: ₹116,327.98, $n = 511$)
  * **Female Mean Sales**: ₹136,883.21 (Std Dev: ₹111,788.03, $n = 489$)
  * **T-statistic**: $0.6820$
  * **p-value**: $0.495389$
* **Statistical Decision**: Since $p\text{-value} = 0.495 > 0.05$, we **fail to reject the null hypothesis ($H_0$)**.
* **Business Interpretation**: There is no statistically significant difference in transaction spending between male and female customers at ApexPlanet. The observed ₹4,924.13 difference in averages is due to random variance. Marketing efforts should treat both genders as having equal purchasing power.

---

### Test 2: One-Way ANOVA (Age Group vs. Total Sales)

* **Business Question**: Does a customer's age group impact the average value of their transaction?
* **Hypotheses**:
  * **$H_0$ (Null Hypothesis)**: $\mu_{\text{18-25}} = \mu_{\text{26-35}} = \mu_{\text{36-50}} = \mu_{\text{51-65}}$ (The average transaction value is equal across all age groups).
  * **$H_1$ (Alternative Hypothesis)**: At least one age group has a different average transaction value.
* **Test Selection**: A **One-way Analysis of Variance (ANOVA)** is the standard method for comparing the means of three or more independent groups.
* **Statistical Outputs**:
  * **Group Averages**:
    * **18-25**: Mean = ₹141,038.59, Std Dev = ₹109,151.21 ($n = 158$)
    * **26-35**: Mean = ₹135,307.47, Std Dev = ₹118,718.67 ($n = 219$)
    * **36-50**: Mean = ₹144,189.31, Std Dev = ₹112,121.07 ($n = 316$)
    * **51-65**: Mean = ₹136,544.57, Std Dev = ₹115,597.87 ($n = 307$)
  * **F-statistic**: $0.3538$
  * **p-value**: $0.786434$
* **Statistical Decision**: Since $p\text{-value} = 0.786 > 0.05$, we **fail to reject the null hypothesis ($H_0$)**.
* **Business Interpretation**: Customer age group has no statistically significant influence on transaction values. High-ticket purchasing power remains highly consistent across all generations. Marketing campaigns should not exclude older or younger groups on the assumption of lower purchasing power.

---

### Test 3: Chi-Square Test of Independence (Gender vs. Product Category Purchased)

* **Business Question**: Is there an association between a customer's gender and the product categories they choose to buy?
* **Hypotheses**:
  * **$H_0$ (Null Hypothesis)**: Customer gender and product category choice are independent (no association).
  * **$H_1$ (Alternative Hypothesis)**: Customer gender and product category choice are dependent (significant association exists).
* **Test Selection**: A **Pearson's Chi-Square Test of Independence** is used to determine whether there is a statistically significant association between two categorical variables.
* **Contingency Table (Gender x Category)**:
  
  | Gender | Education | Electronics | Fashion | Furniture | Grocery | Total |
  | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
  | **Female** | 96 | 158 | 89 | 74 | 72 | **489** |
  | **Male** | 82 | 196 | 67 | 85 | 81 | **511** |
  | **Total** | **178** | **354** | **156** | **159** | **153** | **1000** |

* **Statistical Outputs**:
  * **Chi-Square Statistic**: $9.0936$
  * **Degrees of Freedom**: 4
  * **p-value**: $0.058802$
* **Statistical Decision**: Since $p\text{-value} = 0.0588 > 0.05$, we **fail to reject the null hypothesis ($H_0$)** at the standard 95% confidence level.
* **Business Interpretation**: Customer gender and product category preferences are statistically independent. However, because the p-value is extremely close to the significance boundary ($0.0588 \approx 0.06$), there is a *marginal directional trend* indicating males are slightly more inclined toward Electronics and females toward Fashion. We should treat product preference as largely gender-neutral but monitor this trend as more data is collected.

---

### Test 4: Pearson Correlation Test (Customer Age vs. Total Sales)

* **Business Question**: Is there a continuous linear relationship between customer age and the amount they spend?
* **Hypotheses**:
  * **$H_0$ (Null Hypothesis)**: $\rho = 0$ (There is no linear correlation between customer age and transaction value).
  * **$H_1$ (Alternative Hypothesis)**: $\rho \neq 0$ (There is a significant linear correlation between customer age and transaction value).
* **Test Selection**: **Pearson's Correlation Coefficient ($r$)** measures the strength and direction of the linear relationship between two continuous numerical variables.
* **Statistical Outputs**:
  * **Pearson Correlation Coefficient ($r$)**: $0.0013$
  * **p-value**: $0.967395$
* **Statistical Decision**: Since $p\text{-value} = 0.967 > 0.05$, we **fail to reject the null hypothesis ($H_0$)**.
* **Business Interpretation**: The correlation between customer age and transaction value is effectively zero ($r = 0.0013$). Spending is completely independent of raw age. The platform's high Average Order Value (AOV) is driven by products themselves (e.g., bulk buys or premium items) rather than older customers having larger checkbooks.

---

## 🛠️ 3. Python Implementation Script

The tests were executed using Python's standard data science ecosystem (`scipy.stats` and `pandas`). Below is the complete code snippet used to run these validations:

```python
import pandas as pd
from scipy import stats

# 1. Load Cleaned Dataset
df = pd.read_csv("Cleaned_Sales_Dataset.csv")

# 2. Test 1: T-Test (Gender vs. Total Sales)
male_sales = df[df['Gender'] == 'Male']['Total_Sales']
female_sales = df[df['Gender'] == 'Female']['Total_Sales']
t_stat, p_val_t = stats.ttest_ind(male_sales, female_sales, nan_policy='omit')
print(f"T-Test: T-stat = {t_stat:.4f}, p-value = {p_val_t:.6f}")

# 3. Test 2: ANOVA (Age Group vs. Total Sales)
groups = ['18-25', '26-35', '36-50', '51-65']
age_groups_data = [df[df['Age_Group'] == grp]['Total_Sales'].dropna() for grp in groups]
f_stat, p_val_anova = stats.f_oneway(*age_groups_data)
print(f"ANOVA: F-stat = {f_stat:.4f}, p-value = {p_val_anova:.6f}")

# 4. Test 3: Chi-Square (Gender vs. Category)
contingency_table = pd.crosstab(df['Gender'], df['Category'])
chi2, p_val_chi2, dof, expected = stats.chi2_contingency(contingency_table)
print(f"Chi-Square: Chi2-stat = {chi2:.4f}, p-value = {p_val_chi2:.6f}")

# 5. Test 4: Pearson Correlation (Age vs. Total Sales)
r_coef, p_val_corr = stats.pearsonr(df['Age'], df['Total_Sales'])
print(f"Correlation: r = {r_coef:.4f}, p-value = {p_val_corr:.6f}")
```

---

## 💡 4. The Value of Non-Significant Results

In data science, there is a common misconception that "non-significant" p-values represent a failed analysis. In business, however, these results are incredibly valuable:

1. **Mythbusting Demographic Biases**: The business does not need to waste resources designing gender-specific website themes or launching age-restricted advertising. The data shows that a 22-year-old female, a 45-year-old male, and a 62-year-old customer spend similarly.
2. **Simplified Marketing Operations**: Marketing teams can run unified, brand-focused and category-interest campaigns without complex demographic segmentations. 
3. **Pivoting to Real Value Drivers**: Since demographics do not differentiate customer behavior, the business should pivot its attention to **behavioral metrics** (purchase frequency, loyalty segments, and geographic location) where the actual revenue differences reside.
