import pandas as pd

# Load dataset
file_path = r"C:\Users\vinay\OneDrive\Documents\Data_analyst_course\PROJECT\DATASETS\sample_-_superstore-Orders.csv"

df = pd.read_csv(file_path)

# Convert Order Date to datetime
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

# 1. Total Sales
total_sales = df["Sales"].sum()

# 2. Total Profit
total_profit = df["Profit"].sum()

# 3. Sales by Category
category_sales = df.groupby("Category")["Sales"].sum()

# 4. Sales by Region
region_sales = df.groupby("Region")["Sales"].sum()

# 5. Monthly Sales
monthly_sales = (
    df.groupby(df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
    .sort_index()
)

# Display results
print("\n========== PANDAS BUSINESS METRICS ==========")

print("\n1. Total Sales:")
print(round(total_sales, 2))

print("\n2. Total Profit:")
print(round(total_profit, 2))

print("\n3. Sales by Category:")
print(category_sales.round(2))

print("\n4. Sales by Region:")
print(region_sales.round(2))

print("\n5. Monthly Sales:")
print(monthly_sales.round(2))

