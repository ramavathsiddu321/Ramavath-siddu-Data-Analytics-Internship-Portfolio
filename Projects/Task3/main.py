import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec
import seaborn as sns
import sqlite3
import os
import warnings
warnings.filterwarnings('ignore')

# ── Configuration ──────────────────────────────────────────────────────────────
# FIX 1: Using raw strings (r"...") for Windows paths to avoid Unicode escape errors
DATA_PATH   = r"C:\Users\cadet\Desktop\internship\Task_3\Cleaned_Sales_Dataset.csv"
OUTPUT_DIR  = r"C:\Users\cadet\Desktop\internship\Task_3"
DB_PATH     = os.path.join(OUTPUT_DIR, "sales_analysis.db")

# Professional color palette
PALETTE     = ["#2E86AB", "#A23B72", "#F18F01", "#C73E1D", "#3B1F2B"]
SEGMENT_CLR = {"High Value": "#2E86AB", "Medium Value": "#F18F01", "Low Value": "#C73E1D"}
BG_COLOR    = "#F8F9FA"
ACCENT      = "#2E86AB"

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'figure.dpi': 150,
})

# ══════════════════════════════════════════════════════════════════════════════
# STEP 1 — LOAD & VALIDATE DATA
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "="*70)
print("  STEP 1: LOADING & VALIDATING DATA")
print("="*70)

df = pd.read_csv(DATA_PATH)
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Total_Sales'] = pd.to_numeric(df['Total_Sales'], errors='coerce')
df['Unit_Price']  = pd.to_numeric(df['Unit_Price'],  errors='coerce')
df['Quantity']    = pd.to_numeric(df['Quantity'],    errors='coerce')

# Drop unknown cities for cleaner analysis
df_clean = df[df['City'] != 'Unknown'].copy()

REQUIRED = ['Order_ID','Order_Date','Customer_ID','Customer_Name','Age','Gender',
            'City','Product','Category','Quantity','Unit_Price','Total_Sales',
            'Order_Year','Order_Month','Age_Group']
missing = [c for c in REQUIRED if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns: {missing}")

print(f"  ✓ Dataset loaded         : {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"  ✓ Unique customers       : {df['Customer_ID'].nunique():,}")
print(f"  ✓ Unique orders          : {df['Order_ID'].nunique():,}")
print(f"  ✓ Date range             : {df['Order_Date'].min().date()} → {df['Order_Date'].max().date()}")
print(f"  ✓ Categories             : {df['Category'].nunique()}")
print(f"  ✓ Cities (excl. Unknown) : {df_clean['City'].nunique()}")
print(f"  ✓ Null values            : {df.isnull().sum().sum()}")

# ══════════════════════════════════════════════════════════════════════════════
# STEP 2 — CALCULATE KPIs
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "="*70)
print("  STEP 2: KPI CALCULATION")
print("="*70)

total_revenue   = df['Total_Sales'].sum()
total_orders    = df['Order_ID'].nunique()
total_customers = df['Customer_ID'].nunique()
aov             = total_revenue / total_orders

# Customer-level aggregations
cust_df = df.groupby('Customer_ID').agg(
    Revenue=('Total_Sales', 'sum'),
    Orders =('Order_ID', 'count')
).reset_index()

clv              = cust_df['Revenue'].mean()
avg_freq         = cust_df['Orders'].mean()
repeat_customers = (cust_df['Orders'] >= 2).sum()
retention_rate   = (repeat_customers / total_customers) * 100

print(f"  ✓ Total Revenue          : ₹{total_revenue:,.2f}")
print(f"  ✓ Total Orders           : {total_orders:,}")
print(f"  ✓ Total Customers        : {total_customers:,}")
print(f"  ✓ Average Order Value    : ₹{aov:,.2f}")
print(f"  ✓ Customer Lifetime Value: ₹{clv:,.2f}")
print(f"  ✓ Repeat Customers       : {repeat_customers:,}")
print(f"  ✓ Retention Rate         : {retention_rate:.1f}%")
print(f"  ✓ Avg Purchase Frequency : {avg_freq:.2f} orders/customer")

# Export KPI Summary CSV
kpi_df = pd.DataFrame({
    'KPI': ['Total Revenue','Total Orders','Total Customers',
            'Average Order Value','Customer Lifetime Value',
            'Repeat Customers','Retention Rate (%)','Avg Purchase Frequency'],
    'Value': [f"₹{total_revenue:,.2f}", f"{total_orders:,}", f"{total_customers:,}",
              f"₹{aov:,.2f}", f"₹{clv:,.2f}",
              f"{repeat_customers:,}", f"{retention_rate:.1f}%", f"{avg_freq:.2f}"]
})
kpi_df.to_csv(os.path.join(OUTPUT_DIR, "KPI_Summary.csv"), index=False)
print("  ✓ KPI_Summary.csv exported")

# ══════════════════════════════════════════════════════════════════════════════
# STEP 3 — CUSTOMER SEGMENTATION
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "="*70)
print("  STEP 3: CUSTOMER SEGMENTATION")
print("="*70)

cust_df['AOV'] = cust_df['Revenue'] / cust_df['Orders']

# Scoring each dimension (0-100)
def score(series):
    mn, mx = series.min(), series.max()
    if mx == mn:
        return pd.Series([50]*len(series), index=series.index)
    return ((series - mn) / (mx - mn) * 100).round(2)

cust_df['Revenue_Score']  = score(cust_df['Revenue'])
cust_df['Frequency_Score']= score(cust_df['Orders'])
cust_df['AOV_Score']      = score(cust_df['AOV'])
cust_df['Composite_Score']= (cust_df['Revenue_Score']*0.5 +
                             cust_df['Frequency_Score']*0.3 +
                             cust_df['AOV_Score']*0.2)

# Segment assignment
def assign_segment(score):
    if score >= 60:
        return 'High Value'
    elif score >= 30:
        return 'Medium Value'
    else:
        return 'Low Value'

cust_df['Segment'] = cust_df['Composite_Score'].apply(assign_segment)

seg_summary = cust_df.groupby('Segment').agg(
    Customer_Count  =('Customer_ID','count'),
    Total_Revenue   =('Revenue','sum'),
    Avg_Revenue     =('Revenue','mean'),
    Avg_Frequency   =('Orders','mean'),
    Avg_AOV         =('AOV','mean')
).reset_index()
seg_summary['Revenue_Pct'] = (seg_summary['Total_Revenue'] / total_revenue * 100).round(2)

print("\n  Customer Segmentation Results:")
print(f"  {'Segment':<15} {'Customers':>10} {'Revenue':>14} {'Rev%':>7} {'Avg Spend':>12} {'Avg Orders':>11}")
print(f"  {'-'*72}")
for _, r in seg_summary.iterrows():
    print(f"  {r['Segment']:<15} {r['Customer_Count']:>10,} "
          f"₹{r['Total_Revenue']:>12,.0f} {r['Revenue_Pct']:>6.1f}% "
          f"₹{r['Avg_Revenue']:>10,.0f} {r['Avg_Frequency']:>10.2f}")

cust_df.to_csv(os.path.join(OUTPUT_DIR, "Customer_Segments.csv"), index=False)
print("\n  ✓ Customer_Segments.csv exported")

# ══════════════════════════════════════════════════════════════════════════════
# STEP 4 — SQLITE DATABASE & SQL ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "="*70)
print("  STEP 4: SQLITE DATABASE SETUP")
print("="*70)

conn = sqlite3.connect(DB_PATH)

# FIX 2: Convert any pandas Period objects to string before sending to SQLite
for col in df.columns:
    if pd.api.types.is_period_dtype(df[col]):
        df[col] = df[col].astype(str)

for col in cust_df.columns:
    if pd.api.types.is_period_dtype(cust_df[col]):
        cust_df[col] = cust_df[col].astype(str)

df.to_sql('sales', conn, if_exists='replace', index=False)
cust_df.to_sql('customer_segments', conn, if_exists='replace', index=False)
print(f"  ✓ Database created: {DB_PATH}")

SQL_QUERIES = {
    "Q01_Total_Revenue": """
        SELECT
            ROUND(SUM(Total_Sales), 2)       AS Total_Revenue,
            COUNT(DISTINCT Order_ID)         AS Total_Orders,
            COUNT(DISTINCT Customer_ID)      AS Total_Customers,
            ROUND(AVG(Total_Sales), 2)       AS Avg_Order_Value
        FROM sales;
    """,
    "Q02_Revenue_By_Category": """
        SELECT
            Category,
            ROUND(SUM(Total_Sales), 2)                             AS Revenue,
            COUNT(Order_ID)                                        AS Orders,
            ROUND(SUM(Total_Sales)*100.0/(SELECT SUM(Total_Sales) FROM sales), 2) AS Revenue_Pct
        FROM sales
        GROUP BY Category
        ORDER BY Revenue DESC;
    """,
    "Q03_Top_Products": """
        SELECT
            Product,
            Category,
            ROUND(SUM(Total_Sales), 2) AS Revenue,
            COUNT(Order_ID)            AS Orders,
            ROUND(AVG(Unit_Price), 2)  AS Avg_Price
        FROM sales
        GROUP BY Product, Category
        ORDER BY Revenue DESC
        LIMIT 10;
    """,
    "Q04_Top_Cities": """
        SELECT
            City,
            ROUND(SUM(Total_Sales), 2) AS Revenue,
            COUNT(Order_ID)            AS Orders,
            COUNT(DISTINCT Customer_ID) AS Customers
        FROM sales
        WHERE City != 'Unknown'
        GROUP BY City
        ORDER BY Revenue DESC;
    """,
    "Q05_Top_Customers": """
        SELECT
            Customer_ID,
            Customer_Name,
            City,
            ROUND(SUM(Total_Sales), 2) AS Total_Spent,
            COUNT(Order_ID)            AS Total_Orders,
            ROUND(AVG(Total_Sales), 2) AS Avg_Order_Value
        FROM sales
        GROUP BY Customer_ID, Customer_Name, City
        ORDER BY Total_Spent DESC
        LIMIT 15;
    """,
    "Q06_Revenue_By_Month": """
        SELECT
            Order_Year,
            Order_Month,
            ROUND(SUM(Total_Sales), 2)       AS Monthly_Revenue,
            COUNT(Order_ID)                   AS Orders,
            COUNT(DISTINCT Customer_ID)       AS Customers
        FROM sales
        GROUP BY Order_Year, Order_Month
        ORDER BY Order_Year, Order_Month;
    """,
    "Q07_Revenue_By_Gender": """
        SELECT
            Gender,
            ROUND(SUM(Total_Sales), 2)                             AS Revenue,
            COUNT(Order_ID)                                        AS Orders,
            ROUND(AVG(Total_Sales), 2)                            AS Avg_Order_Value,
            ROUND(SUM(Total_Sales)*100.0/(SELECT SUM(Total_Sales) FROM sales), 2) AS Revenue_Pct
        FROM sales
        GROUP BY Gender
        ORDER BY Revenue DESC;
    """,
    "Q08_Revenue_By_Age_Group": """
        SELECT
            Age_Group,
            ROUND(SUM(Total_Sales), 2) AS Revenue,
            COUNT(Order_ID)            AS Orders,
            COUNT(DISTINCT Customer_ID) AS Customers,
            ROUND(AVG(Total_Sales), 2) AS Avg_Order_Value
        FROM sales
        GROUP BY Age_Group
        ORDER BY Revenue DESC;
    """,
    "Q09_Customer_Segmentation": """
        SELECT
            Segment,
            COUNT(Customer_ID)          AS Customer_Count,
            ROUND(SUM(Revenue), 2)      AS Total_Revenue,
            ROUND(AVG(Revenue), 2)      AS Avg_Revenue,
            ROUND(AVG(Orders), 2)       AS Avg_Orders,
            ROUND(AVG(AOV), 2)          AS Avg_AOV
        FROM customer_segments
        GROUP BY Segment
        ORDER BY Total_Revenue DESC;
    """,
    "Q10_Repeat_Customers": """
        SELECT
            Customer_ID,
            Customer_Name,
            COUNT(Order_ID)             AS Purchase_Count,
            ROUND(SUM(Total_Sales), 2)  AS Total_Spent,
            MIN(Order_Date)             AS First_Purchase,
            MAX(Order_Date)             AS Last_Purchase
        FROM sales
        GROUP BY Customer_ID, Customer_Name
        HAVING COUNT(Order_ID) >= 2
        ORDER BY Purchase_Count DESC, Total_Spent DESC
        LIMIT 20;
    """,
    "Q11_AOV_By_Category_Gender": """
        SELECT
            Category,
            Gender,
            ROUND(AVG(Total_Sales), 2)  AS Avg_Order_Value,
            ROUND(SUM(Total_Sales), 2)  AS Total_Revenue,
            COUNT(Order_ID)             AS Orders
        FROM sales
        GROUP BY Category, Gender
        ORDER BY Category, Avg_Order_Value DESC;
    """,
    "Q12_Weekly_Pattern": """
        SELECT
            Order_DayOfWeek,
            ROUND(SUM(Total_Sales), 2)  AS Revenue,
            COUNT(Order_ID)             AS Orders,
            ROUND(AVG(Total_Sales), 2)  AS Avg_Order_Value
        FROM sales
        GROUP BY Order_DayOfWeek
        ORDER BY Revenue DESC;
    """
}

# Execute queries and collect results
sql_results = {}
for qname, qsql in SQL_QUERIES.items():
    result_df = pd.read_sql_query(qsql, conn)
    sql_results[qname] = result_df

print(f"  ✓ {len(SQL_QUERIES)} SQL queries executed successfully")

# FIX 3: Add encoding='utf-8' so Python can write the Rupee (₹) symbol
with open(os.path.join(OUTPUT_DIR, "SQL_Queries.sql"), 'w', encoding='utf-8') as f:
    f.write("-- ================================================================\n")
    f.write("-- APEXPLANET TASK 3 — SQL BUSINESS INTELLIGENCE QUERIES\n")
    f.write("-- Dataset: Cleaned_Sales_Dataset.csv (SQLite)\n")
    f.write("-- ================================================================\n\n")
    for qname, qsql in SQL_QUERIES.items():
        f.write(f"-- {qname.replace('_',' ')}\n")
        f.write(qsql.strip() + "\n\n")
print("  ✓ SQL_Queries.sql exported")

# FIX 3: Add encoding='utf-8' here as well
with open(os.path.join(OUTPUT_DIR, "SQL_Results.txt"), 'w', encoding='utf-8') as f:
    f.write("="*70 + "\n")
    f.write("  APEXPLANET TASK 3 — SQL QUERY RESULTS\n")
    f.write("="*70 + "\n\n")
    for qname, result_df in sql_results.items():
        f.write(f"\n{'='*70}\n")
        f.write(f"  {qname.replace('_',' ')}\n")
        f.write(f"{'='*70}\n")
        f.write(result_df.to_string(index=False))
        f.write("\n")
print("  ✓ SQL_Results.txt exported")

# ══════════════════════════════════════════════════════════════════════════════
# STEP 5 — VISUALIZATIONS
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "="*70)
print("  STEP 5: GENERATING VISUALIZATIONS")
print("="*70)

def save_fig(fig, filename):
    path = os.path.join(OUTPUT_DIR, filename)
    fig.savefig(path, dpi=150, bbox_inches='tight',
                facecolor=BG_COLOR, edgecolor='none')
    plt.close(fig)
    print(f"  ✓ {filename}")

# ── 1. Customer Segmentation ──────────────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(18, 6), facecolor=BG_COLOR)
fig.suptitle("Customer Segmentation Analysis", fontsize=18, fontweight='bold',
             color='#222', y=1.02)

seg_order = ['High Value', 'Medium Value', 'Low Value']
seg_colors = [SEGMENT_CLR[s] for s in seg_order if s in seg_summary['Segment'].values]
s_plot = seg_summary.set_index('Segment').reindex(
    [s for s in seg_order if s in seg_summary['Segment'].values])

# Pie — customer distribution
ax = axes[0]
wedges, texts, autotexts = ax.pie(
    s_plot['Customer_Count'], labels=s_plot.index,
    colors=seg_colors, autopct='%1.1f%%',
    startangle=90, pctdistance=0.8,
    wedgeprops=dict(edgecolor='white', linewidth=2))
for at in autotexts: at.set_fontsize(11)
ax.set_title("Customer Distribution", fontsize=13, fontweight='bold', pad=15)
ax.set_facecolor(BG_COLOR)

# Bar — revenue contribution
ax = axes[1]
bars = ax.bar(s_plot.index, s_plot['Revenue_Pct'], color=seg_colors,
              edgecolor='white', linewidth=1.5, width=0.55)
for bar, val in zip(bars, s_plot['Revenue_Pct']):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
            f"{val:.1f}%", ha='center', fontsize=11, fontweight='bold')
ax.set_title("Revenue Contribution (%)", fontsize=13, fontweight='bold')
ax.set_ylabel("Revenue %", fontsize=11)
ax.set_facecolor(BG_COLOR)
ax.set_ylim(0, s_plot['Revenue_Pct'].max() * 1.2)

# Bar — average spending
ax = axes[2]
bars = ax.bar(s_plot.index, s_plot['Avg_Revenue']/1000, color=seg_colors,
              edgecolor='white', linewidth=1.5, width=0.55)
for bar, val in zip(bars, s_plot['Avg_Revenue']):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
            f"₹{val:,.0f}", ha='center', fontsize=10, fontweight='bold')
ax.set_title("Avg Customer Revenue (₹K)", fontsize=13, fontweight='bold')
ax.set_ylabel("Avg Revenue (₹ Thousands)", fontsize=11)
ax.set_facecolor(BG_COLOR)

plt.tight_layout(pad=2)
save_fig(fig, "Customer_Segmentation.png")

# ── 2. Revenue by Category ────────────────────────────────────────────────────
cat_rev = sql_results['Q02_Revenue_By_Category'].copy()
fig, axes = plt.subplots(1, 2, figsize=(16, 6), facecolor=BG_COLOR)
fig.suptitle("Revenue by Category", fontsize=18, fontweight='bold', color='#222')

ax = axes[0]
bars = ax.barh(cat_rev['Category'], cat_rev['Revenue']/1e6,
               color=PALETTE[:len(cat_rev)], edgecolor='white', linewidth=1.5, height=0.6)
for bar, val in zip(bars, cat_rev['Revenue']):
    ax.text(bar.get_width()+0.01, bar.get_y()+bar.get_height()/2,
            f"₹{val/1e6:.2f}M", va='center', fontsize=11, fontweight='bold')
ax.set_xlabel("Revenue (₹ Millions)", fontsize=12)
ax.set_title("Revenue by Category (₹M)", fontsize=13, fontweight='bold')
ax.set_facecolor(BG_COLOR)

ax = axes[1]
wedges, texts, autotexts = ax.pie(
    cat_rev['Revenue'], labels=cat_rev['Category'],
    colors=PALETTE[:len(cat_rev)], autopct='%1.1f%%',
    startangle=90, pctdistance=0.82,
    wedgeprops=dict(edgecolor='white', linewidth=2))
for at in autotexts: at.set_fontsize(11)
ax.set_title("Category Revenue Share", fontsize=13, fontweight='bold')
ax.set_facecolor(BG_COLOR)

plt.tight_layout(pad=2)
save_fig(fig, "Revenue_By_Category.png")

# ── 3. Revenue by City ────────────────────────────────────────────────────────
city_rev = sql_results['Q04_Top_Cities'].copy()
fig, ax = plt.subplots(figsize=(14, 6), facecolor=BG_COLOR)
ax.set_facecolor(BG_COLOR)
colors_city = plt.cm.Blues_r(np.linspace(0.3, 0.85, len(city_rev)))
bars = ax.bar(city_rev['City'], city_rev['Revenue']/1e6,
              color=colors_city, edgecolor='white', linewidth=1.5, width=0.6)
for bar, val in zip(bars, city_rev['Revenue']):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.05,
            f"₹{val/1e6:.2f}M", ha='center', fontsize=11, fontweight='bold', color='#222')
ax.set_title("Revenue by City", fontsize=18, fontweight='bold', color='#222')
ax.set_xlabel("City", fontsize=13)
ax.set_ylabel("Revenue (₹ Millions)", fontsize=13)
ax.tick_params(axis='x', rotation=15)
plt.tight_layout(pad=2)
save_fig(fig, "Revenue_By_City.png")

# ── 4. Revenue by Gender ──────────────────────────────────────────────────────
gen_rev = sql_results['Q07_Revenue_By_Gender'].copy()
fig, axes = plt.subplots(1, 2, figsize=(13, 5), facecolor=BG_COLOR)
fig.suptitle("Revenue Analysis by Gender", fontsize=16, fontweight='bold', color='#222')

gcolors = ['#2E86AB', '#A23B72']
ax = axes[0]
wedges, texts, autotexts = ax.pie(
    gen_rev['Revenue'], labels=gen_rev['Gender'],
    colors=gcolors, autopct='%1.1f%%', startangle=90,
    wedgeprops=dict(edgecolor='white', linewidth=3), pctdistance=0.82)
for at in autotexts: at.set_fontsize(13)
ax.set_title("Revenue Share by Gender", fontsize=13, fontweight='bold')
ax.set_facecolor(BG_COLOR)

ax = axes[1]
bars = ax.bar(gen_rev['Gender'], gen_rev['Avg_Order_Value'],
              color=gcolors, edgecolor='white', linewidth=2, width=0.45)
for bar, val in zip(bars, gen_rev['Avg_Order_Value']):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+200,
            f"₹{val:,.0f}", ha='center', fontsize=12, fontweight='bold')
ax.set_title("Avg Order Value by Gender", fontsize=13, fontweight='bold')
ax.set_ylabel("Avg Order Value (₹)", fontsize=12)
ax.set_facecolor(BG_COLOR)

plt.tight_layout(pad=2)
save_fig(fig, "Revenue_By_Gender.png")

# ── 5. Revenue by Age Group ───────────────────────────────────────────────────
age_rev = sql_results['Q08_Revenue_By_Age_Group'].copy()
age_rev = age_rev.sort_values('Age_Group')
fig, axes = plt.subplots(1, 2, figsize=(14, 5), facecolor=BG_COLOR)
fig.suptitle("Revenue Analysis by Age Group", fontsize=16, fontweight='bold', color='#222')

acolors = ['#2E86AB', '#F18F01', '#A23B72', '#C73E1D'][:len(age_rev)]
ax = axes[0]
bars = ax.bar(age_rev['Age_Group'], age_rev['Revenue']/1e6,
              color=acolors, edgecolor='white', linewidth=1.5, width=0.55)
for bar, val in zip(bars, age_rev['Revenue']):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.05,
            f"₹{val/1e6:.2f}M", ha='center', fontsize=11, fontweight='bold')
ax.set_title("Revenue by Age Group (₹M)", fontsize=13, fontweight='bold')
ax.set_xlabel("Age Group", fontsize=12)
ax.set_ylabel("Revenue (₹ Millions)", fontsize=12)
ax.set_facecolor(BG_COLOR)

ax = axes[1]
bars = ax.bar(age_rev['Age_Group'], age_rev['Avg_Order_Value'],
              color=acolors, edgecolor='white', linewidth=1.5, width=0.55)
for bar, val in zip(bars, age_rev['Avg_Order_Value']):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+200,
            f"₹{val:,.0f}", ha='center', fontsize=11, fontweight='bold')
ax.set_title("Avg Order Value by Age Group", fontsize=13, fontweight='bold')
ax.set_xlabel("Age Group", fontsize=12)
ax.set_ylabel("Avg Order Value (₹)", fontsize=12)
ax.set_facecolor(BG_COLOR)

plt.tight_layout(pad=2)
save_fig(fig, "Revenue_By_Age_Group.png")

# ── 6. Monthly Revenue Trend ──────────────────────────────────────────────────
monthly = sql_results['Q06_Revenue_By_Month'].copy()
monthly['Period'] = monthly['Order_Year'].astype(str) + '-' + monthly['Order_Month'].astype(str).str.zfill(2)
monthly = monthly.sort_values('Period')

fig, ax = plt.subplots(figsize=(16, 6), facecolor=BG_COLOR)
ax.set_facecolor(BG_COLOR)

ax.fill_between(range(len(monthly)), monthly['Monthly_Revenue']/1e6,
                alpha=0.15, color=ACCENT)
ax.plot(range(len(monthly)), monthly['Monthly_Revenue']/1e6,
        color=ACCENT, linewidth=2.5, marker='o', markersize=7,
        markerfacecolor='white', markeredgecolor=ACCENT, markeredgewidth=2)

# Annotate peak
peak_idx = monthly['Monthly_Revenue'].idxmax()
peak_pos = monthly.index.get_loc(peak_idx)
ax.annotate(f"Peak\n₹{monthly['Monthly_Revenue'].max()/1e6:.2f}M",
            xy=(peak_pos, monthly['Monthly_Revenue'].max()/1e6),
            xytext=(peak_pos-2, monthly['Monthly_Revenue'].max()/1e6 + 0.5),
            arrowprops=dict(arrowstyle='->', color='#C73E1D', lw=1.5),
            fontsize=10, color='#C73E1D', fontweight='bold')

ax.set_xticks(range(len(monthly)))
ax.set_xticklabels(monthly['Period'], rotation=45, ha='right', fontsize=9)
ax.set_title("Monthly Revenue Trend", fontsize=18, fontweight='bold', color='#222')
ax.set_xlabel("Month", fontsize=13)
ax.set_ylabel("Revenue (₹ Millions)", fontsize=13)
plt.tight_layout(pad=2)
save_fig(fig, "Monthly_Revenue_Trend.png")

# ── 7. Top Customers ──────────────────────────────────────────────────────────
top_cust = sql_results['Q05_Top_Customers'].copy().head(10)
fig, ax = plt.subplots(figsize=(14, 7), facecolor=BG_COLOR)
ax.set_facecolor(BG_COLOR)

ccolors = plt.cm.Blues_r(np.linspace(0.25, 0.85, len(top_cust)))
bars = ax.barh(top_cust['Customer_Name'], top_cust['Total_Spent']/1000,
               color=ccolors, edgecolor='white', linewidth=1.5, height=0.65)
for bar, val in zip(bars, top_cust['Total_Spent']):
    ax.text(bar.get_width()+0.5, bar.get_y()+bar.get_height()/2,
            f"₹{val:,.0f}", va='center', fontsize=10, fontweight='bold')

ax.set_title("Top 10 Customers by Revenue", fontsize=16, fontweight='bold', color='#222')
ax.set_xlabel("Total Revenue (₹ Thousands)", fontsize=13)
ax.invert_yaxis()
plt.tight_layout(pad=2)
save_fig(fig, "Top_Customers.png")

# ── 8. Correlation Heatmap ────────────────────────────────────────────────────
numeric_cols = df[['Age','Quantity','Unit_Price','Total_Sales']].copy()
corr_matrix = numeric_cols.corr()

fig, ax = plt.subplots(figsize=(8, 6), facecolor=BG_COLOR)
ax.set_facecolor(BG_COLOR)
mask = np.zeros_like(corr_matrix, dtype=bool)
np.fill_diagonal(mask, True)  # keep diagonal visible
sns.heatmap(corr_matrix, annot=True, fmt='.3f', cmap='Blues',
            ax=ax, linewidths=1, linecolor='white',
            annot_kws={'size': 13, 'weight': 'bold'},
            cbar_kws={'shrink': 0.8})
ax.set_title("Correlation Heatmap — Numerical Features",
             fontsize=14, fontweight='bold', color='#222', pad=15)
plt.tight_layout(pad=2)
save_fig(fig, "Correlation_Heatmap.png")

# ══════════════════════════════════════════════════════════════════════════════
# STEP 6 — POWER BI EXPORT DATASETS
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "="*70)
print("  STEP 6: EXPORTING POWER BI DATASETS")
print("="*70)

# Main fact table with segment
df_with_seg = df.merge(cust_df[['Customer_ID','Segment','Composite_Score']], on='Customer_ID', how='left')
df_with_seg.to_csv(os.path.join(OUTPUT_DIR, "PowerBI_Sales_Fact.csv"), index=False)

# Monthly summary
monthly.to_csv(os.path.join(OUTPUT_DIR, "PowerBI_Monthly_Trend.csv"), index=False)

# Segment summary
seg_summary.to_csv(os.path.join(OUTPUT_DIR, "PowerBI_Segments.csv"), index=False)

print("  ✓ PowerBI_Sales_Fact.csv")
print("  ✓ PowerBI_Monthly_Trend.csv")
print("  ✓ PowerBI_Segments.csv")

conn.close()

# ══════════════════════════════════════════════════════════════════════════════
# STEP 7 — BUSINESS INSIGHTS SUMMARY
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "="*70)
print("  STEP 7: KEY BUSINESS INSIGHTS")
print("="*70)

top_cat    = cat_rev.iloc[0]
top_cty    = city_rev.iloc[0]
top_gender = gen_rev.iloc[0]
top_age    = age_rev.sort_values('Revenue', ascending=False).iloc[0]
top_seg    = seg_summary.sort_values('Total_Revenue', ascending=False).iloc[0]

# Constructing report text
report_content = f"""
  💡 Top Revenue Category : {top_cat['Category']} (₹{top_cat['Revenue']/1e6:.2f}M, {top_cat['Revenue_Pct']:.1f}% share)
  💡 Top City             : {top_cty['City']} (₹{top_cty['Revenue']/1e6:.2f}M)
  💡 Dominant Gender      : {top_gender['Gender']} ({top_gender['Revenue_Pct']:.1f}% revenue)
  💡 Top Age Group        : {top_age['Age_Group']}
  💡 Top Segment Revenue  : {top_seg['Segment']} ({top_seg['Revenue_Pct']:.1f}% of total)
  💡 Customer Retention   : {retention_rate:.1f}%
  💡 Avg Order Value      : ₹{aov:,.2f}
"""

print(report_content)

# FIX 3: Also added encoding here in case you are writing this string to a separate file later in your code!
# with open(os.path.join(OUTPUT_DIR, "Business_Insights.txt"), 'w', encoding='utf-8') as f:
#     f.write(report_content)

print("="*70)
print("  ✅ ALL STEPS COMPLETED SUCCESSFULLY")
print("="*70)
print("""
  Output Files Generated:
  ├── KPI_Summary.csv
  ├── Customer_Segments.csv
  ├── SQL_Queries.sql
  ├── SQL_Results.txt
  ├── PowerBI_Sales_Fact.csv
  ├── PowerBI_Monthly_Trend.csv
  ├── PowerBI_Segments.csv
  ├── Customer_Segmentation.png
  ├── Revenue_By_Category.png
  ├── Revenue_By_City.png
  ├── Revenue_By_Gender.png
  ├── Revenue_By_Age_Group.png
  ├── Monthly_Revenue_Trend.png
  ├── Top_Customers.png
  └── Correlation_Heatmap.png
""")