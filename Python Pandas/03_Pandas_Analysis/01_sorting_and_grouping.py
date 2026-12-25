import pandas as pd

# 1. Load dataset
file_path = r"C:\Users\vinay\OneDrive\Documents\Data_analyst_course\PROJECT\DATASETS\sample_-_superstore-Orders.csv"

df = pd.read_csv(file_path)

# Convert Order Date
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)


# 2. Sort by Sales
print("\n--- Sales Ascending ---")

print(df.sort_values(by="Sales"))


print("\n--- Sales Descending ---")

print(df.sort_values(
    by="Sales",
    ascending=False
))


# 3. Sort by multiple columns
print("\n--- Category and Sales Sorting ---")

print(df.sort_values(
    by=["Category", "Sales"],
    ascending=[True, False]
))


# 4. Sales by Category
print("\n--- Sales by Category ---")

category_sales = df.groupby(
    "Category"
)["Sales"].sum()

print(category_sales)


# 5. Multiple Aggregations
print("\n--- Category Analysis ---")

category_analysis = df.groupby(
    "Category"
).agg(
    Total_Sales=("Sales", "sum"),
    Average_Sales=("Sales", "mean"),
    Total_Profit=("Profit", "sum")
)

print(category_analysis)


# 6. Top 10 Products
print("\n--- Top 10 Products by Sales ---")

top_products = df.groupby(
    "Product Name"
)["Sales"].sum().sort_values(
    ascending=False
).head(10)

print(top_products)


# 7. Monthly Sales
print("\n--- Monthly Sales ---")

monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum().sort_index()

print(monthly_sales)


# 8. Sales by Region
print("\n--- Sales by Region ---")

region_sales = df.groupby(
    "Region"
)["Sales"].sum().sort_values(
    ascending=False
)

print(region_sales)


# 9. Customers with >5 Distinct Orders
print("\n--- Customers with More Than 5 Orders ---")

customer_orders = df.groupby(
    "Customer ID"
)["Order ID"].nunique()

result = customer_orders[
    customer_orders > 5
]

print(result)

