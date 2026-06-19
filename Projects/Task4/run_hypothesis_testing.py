import pandas as pd
import numpy as np
from scipy import stats
import sys

def run_tests():
    # Load dataset
    df = pd.read_csv(r"C:\Users\cadet\Desktop\internship\Task_3\Cleaned_Sales_Dataset.csv")
    
    out_lines = []
    out_lines.append("======================================================================")
    out_lines.append("  APEXPLANET TASK 4 — STATISTICAL HYPOTHESIS TESTING RESULTS")
    out_lines.append("======================================================================\n")
    
    out_lines.append(f"Dataset Shape: {df.shape[0]} rows x {df.shape[1]} columns\n")
    
    # --------------------------------------------------
    # HYPOTHESIS 1: T-TEST (Gender vs. Total Sales)
    # --------------------------------------------------
    out_lines.append("="*70)
    out_lines.append("HYPOTHESIS 1: T-TEST (Gender vs. Total Sales)")
    out_lines.append("="*70)
    out_lines.append("H0: The average transaction value (Total_Sales) is equal between Male and Female customers.")
    out_lines.append("H1: The average transaction value (Total_Sales) is different between Male and Female customers.")
    
    male_sales = df[df['Gender'] == 'Male']['Total_Sales']
    female_sales = df[df['Gender'] == 'Female']['Total_Sales']
    
    t_stat, p_val_t = stats.ttest_ind(male_sales, female_sales, nan_policy='omit')
    male_mean = male_sales.mean()
    female_mean = female_sales.mean()
    male_std = male_sales.std()
    female_std = female_sales.std()
    
    out_lines.append(f"Male Customers   - Count: {len(male_sales)}, Mean Sales: INR {male_mean:,.2f}, Std Dev: INR {male_std:,.2f}")
    out_lines.append(f"Female Customers - Count: {len(female_sales)}, Mean Sales: INR {female_mean:,.2f}, Std Dev: INR {female_std:,.2f}")
    out_lines.append(f"T-statistic: {t_stat:.4f}")
    out_lines.append(f"P-value: {p_val_t:.6f}")
    out_lines.append(f"Statistically Significant at 95% confidence level? {p_val_t < 0.05}")
    out_lines.append(f"Business Interpretation: Since p-value ({p_val_t:.6f}) is {'less' if p_val_t < 0.05 else 'greater'} than 0.05, we {'reject' if p_val_t < 0.05 else 'fail to reject'} the null hypothesis. There is {'a' if p_val_t < 0.05 else 'no'} statistically significant difference in customer spending behavior by gender.\n")
    
    # --------------------------------------------------
    # HYPOTHESIS 2: ANOVA (Age Group vs. Total Sales)
    # --------------------------------------------------
    out_lines.append("="*70)
    out_lines.append("HYPOTHESIS 2: ANOVA (Age Group vs. Total Sales)")
    out_lines.append("="*70)
    out_lines.append("H0: The average transaction value (Total_Sales) is equal across all age groups.")
    out_lines.append("H1: At least one age group has a different average transaction value (Total_Sales).")
    
    groups = ['18-25', '26-35', '36-50', '51-65']
    age_groups_data = [df[df['Age_Group'] == grp]['Total_Sales'].dropna() for grp in groups]
    f_stat, p_val_anova = stats.f_oneway(*age_groups_data)
    
    out_lines.append("Group Breakdowns:")
    for grp in groups:
        grp_data = df[df['Age_Group'] == grp]['Total_Sales']
        out_lines.append(f"  - Group {grp:5s}: Count: {len(grp_data)}, Mean Sales: INR {grp_data.mean():,.2f}, Std Dev: INR {grp_data.std():,.2f}")
        
    out_lines.append(f"F-statistic: {f_stat:.4f}")
    out_lines.append(f"P-value: {p_val_anova:.6f}")
    out_lines.append(f"Statistically Significant at 95% confidence level? {p_val_anova < 0.05}")
    out_lines.append(f"Business Interpretation: Since p-value ({p_val_anova:.6f}) is {'less' if p_val_anova < 0.05 else 'greater'} than 0.05, we {'reject' if p_val_anova < 0.05 else 'fail to reject'} the null hypothesis. Customer age group {'has' if p_val_anova < 0.05 else 'does not have'} a statistically significant impact on transaction value.\n")
    
    # --------------------------------------------------
    # HYPOTHESIS 3: CHI-SQUARE TEST (Gender vs. Category Preference)
    # --------------------------------------------------
    out_lines.append("="*70)
    out_lines.append("HYPOTHESIS 3: CHI-SQUARE TEST (Gender vs. Product Category Purchased)")
    out_lines.append("="*70)
    out_lines.append("H0: Customer gender and product category purchased are independent (no association).")
    out_lines.append("H1: Customer gender and product category purchased are dependent (significant association).")
    
    contingency_table = pd.crosstab(df['Gender'], df['Category'])
    out_lines.append("Contingency Table (Gender x Category):")
    out_lines.append(contingency_table.to_string())
    
    chi2, p_val_chi2, dof, expected = stats.chi2_contingency(contingency_table)
    out_lines.append(f"Chi-square Statistic: {chi2:.4f}")
    out_lines.append(f"P-value: {p_val_chi2:.6f}")
    out_lines.append(f"Degrees of Freedom: {dof}")
    out_lines.append(f"Statistically Significant at 95% confidence level? {p_val_chi2 < 0.05}")
    out_lines.append(f"Business Interpretation: Since p-value ({p_val_chi2:.6f}) is {'less' if p_val_chi2 < 0.05 else 'greater'} than 0.05, we {'reject' if p_val_chi2 < 0.05 else 'fail to reject'} the null hypothesis. Customer gender and product category preference are {'dependent' if p_val_chi2 < 0.05 else 'independent'} (no significant association exists).\n")
    
    # --------------------------------------------------
    # HYPOTHESIS 4: CORRELATION TEST (Age vs. Total Sales)
    # --------------------------------------------------
    out_lines.append("="*70)
    out_lines.append("HYPOTHESIS 4: CORRELATION TEST (Customer Age vs. Total Sales)")
    out_lines.append("="*70)
    out_lines.append("H0: There is no linear correlation between customer age and total sales value (correlation coefficient r = 0).")
    out_lines.append("H1: There is a significant linear correlation between customer age and total sales value (correlation coefficient r != 0).")
    
    corr_coef, p_val_corr = stats.pearsonr(df['Age'], df['Total_Sales'])
    out_lines.append(f"Pearson Correlation Coefficient r: {corr_coef:.4f}")
    out_lines.append(f"P-value: {p_val_corr:.6f}")
    out_lines.append(f"Statistically Significant at 95% confidence level? {p_val_corr < 0.05}")
    out_lines.append(f"Business Interpretation: Since p-value ({p_val_corr:.6f}) is {'less' if p_val_corr < 0.05 else 'greater'} than 0.05, we {'reject' if p_val_corr < 0.05 else 'fail to reject'} the null hypothesis. There is {'a' if p_val_corr < 0.05 else 'no'} statistically significant correlation between customer age and purchase size, indicating {'an age-independent buying pattern' if p_val_corr >= 0.05 else 'a strong relationship'}.\n")
    
    # Write to file
    with open(r"C:\Users\cadet\Desktop\internship\Task_4\statistical_results.txt", 'w', encoding='utf-8') as f:
        f.write("\n".join(out_lines))
    
    print("SUCCESS: Statistical test results written to c:\\Users\\cadet\\Desktop\\internship\\Task_4\\statistical_results.txt")
    print("\nSUMMARY OF RESULTS:")
    print(f"1. Gender vs Sales T-Test  : p-value = {p_val_t:.6f} (Significant: {p_val_t < 0.05})")
    print(f"2. Age Group ANOVA         : p-value = {p_val_anova:.6f} (Significant: {p_val_anova < 0.05})")
    print(f"3. Gender vs Category Chi2 : p-value = {p_val_chi2:.6f} (Significant: {p_val_chi2 < 0.05})")
    print(f"4. Age vs Sales Correlation: p-value = {p_val_corr:.6f} (Significant: {p_val_corr < 0.05})")

if __name__ == "__main__":
    run_tests()
