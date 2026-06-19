import pandas as pd
import numpy as np


print("--- Phase 1: Data Loading & Profiling ---")
file_path = r"C:\Users\cadet\Desktop\internship\Task_1\ApexPlanet_DataAnalytics_Dataset.xlsx"
df = pd.read_excel(file_path)


print("\nDataset Info:")
df.info()

print("\nMissing Values Count:")
print(df.isnull().sum())

print("\nDuplicate Rows Count:", df.duplicated().sum())


print("\n--- Phase 2: Data Cleaning & Transformation ---")



median_age = df['Age'].median()
df['Age'] = df['Age'].fillna(median_age)


df['City'] = df['City'].fillna('Unknown')


print("Missing values after handling:\n", df.isnull().sum())


df['Order_Date'] = pd.to_datetime(df['Order_Date'])



df['City'] = df['City'].str.title()
df['Product'] = df['Product'].str.title()
df['Category'] = df['Category'].str.title()


df['Age'] = np.where(df['Age'] > 100, 100, df['Age'])
df['Age'] = np.where(df['Age'] < 18, 18, df['Age'])


df['Age'] = df['Age'].astype(int)



print("\n--- Phase 3: Feature Engineering ---")



df['Order_Year'] = df['Order_Date'].dt.year
df['Order_Month'] = df['Order_Date'].dt.month
df['Order_DayOfWeek'] = df['Order_Date'].dt.day_name()



bins = [17, 25, 35, 50, 65, 100]
labels = ['18-25', '26-35', '36-50', '51-65', '65+']
df['Age_Group'] = pd.cut(df['Age'], bins=bins, labels=labels)



df['Calculated_Total'] = df['Quantity'] * df['Unit_Price']


df = df.drop(columns=['Calculated_Total'])

print("\nSample of engineered dataset:")
print(df[['Order_ID', 'Order_Date', 'Order_Year', 'Age', 'Age_Group']].head())



print("\n--- Phase 4: Exporting Final Dataset ---")
output_file = "Cleaned_Sales_Dataset.csv"
df.to_csv(output_file, index=False)
print(f"Cleaned and transformed data successfully saved to: {output_file}")