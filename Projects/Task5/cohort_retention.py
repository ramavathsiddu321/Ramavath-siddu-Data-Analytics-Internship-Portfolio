import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns
from operator import attrgetter

def calculate_cohorts():
    # Define absolute paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.abspath(os.path.join(base_dir, "..", "Task1", "Cleaned_Sales_Dataset.csv"))
    
    print(f"Loading dataset from: {dataset_path}")
    if not os.path.exists(dataset_path):
        # Fallback to local task 3 file if task 1 is missing
        dataset_path = os.path.abspath(os.path.join(base_dir, "..", "Task3", "Cleaned_Sales_Dataset.csv"))
        print(f"Fallback loading from: {dataset_path}")
        
    df = pd.read_csv(dataset_path)
    
    # 1. Convert Order_Date to datetime
    df['Order_Date'] = pd.to_datetime(df['Order_Date'])
    
    # 2. Derive Order_Month (Period) and Cohort_Month (first purchase period of a customer)
    df['Order_Period'] = df['Order_Date'].dt.to_period('M')
    df['Cohort_Month'] = df.groupby('Customer_ID')['Order_Date'].transform('min').dt.to_period('M')
    
    # 3. Aggregate unique customers per cohort and month
    cohort_group = df.groupby(['Cohort_Month', 'Order_Period']).agg(n_customers=('Customer_ID', 'nunique')).reset_index()
    
    # 4. Calculate Cohort Index (Period_Number: number of months since first purchase)
    cohort_group['Period_Number'] = (cohort_group['Order_Period'] - cohort_group['Cohort_Month']).apply(attrgetter('n'))
    
    # 5. Pivot table to cohort matrix
    cohort_matrix = cohort_group.pivot(index='Cohort_Month', columns='Period_Number', values='n_customers')
    
    # Save raw counts matrix
    cohort_counts_path = os.path.join(base_dir, "cohort_counts.csv")
    cohort_matrix.to_csv(cohort_counts_path)
    print(f"Saved cohort customer counts to: {cohort_counts_path}")
    
    # 6. Calculate retention rate percentages
    cohort_sizes = cohort_matrix.iloc[:, 0]
    retention_matrix = cohort_matrix.divide(cohort_sizes, axis=0)
    
    # Save retention rate matrix
    retention_matrix_path = os.path.join(base_dir, "cohort_retention_matrix.csv")
    retention_matrix.to_csv(retention_matrix_path)
    print(f"Saved cohort retention matrix to: {retention_matrix_path}")
    
    # 7. Generate a professional visualization heatmap
    plt.figure(figsize=(12, 8))
    sns.set_theme(style="white")
    
    # Custom format labels: 10% as 10.0%
    formatted_labels = retention_matrix.applymap(lambda v: f"{v*100:.1f}%" if not np.isnan(v) else "")
    
    # Palette tailored to SaaS themes (Deep Slate/Blue)
    cmap = sns.diverging_palette(220, 20, as_cmap=True)
    
    ax = sns.heatmap(
        retention_matrix, 
        annot=formatted_labels.values, 
        fmt="", 
        cmap="Blues", 
        linewidths=1.5, 
        cbar_kws={'label': 'Retention Rate (%)'},
        annot_kws={"size": 9, "weight": "bold"}
    )
    
    plt.title("ApexPlanet MoM Customer Cohort Retention Analysis (Jan 2025 - Jan 2026)", fontsize=14, pad=20, weight="bold", color="#1e293b")
    plt.ylabel("Cohort Start Month (First Purchase)", fontsize=11, labelpad=10, weight="bold", color="#334155")
    plt.xlabel("Months Active Since First Purchase", fontsize=11, labelpad=10, weight="bold", color="#334155")
    
    # Adjust layout
    plt.tight_layout()
    
    # Save plot as PNG
    heatmap_path = os.path.join(base_dir, "cohort_retention_heatmap.png")
    plt.savefig(heatmap_path, dpi=300)
    plt.close()
    print(f"Successfully generated cohort retention heatmap visualization at: {heatmap_path}")
    
    # Print retention summary for verification
    print("\nCOHORT RETENTION RATES MATRIX:")
    print((retention_matrix * 100).round(2).to_string())

if __name__ == "__main__":
    calculate_cohorts()
