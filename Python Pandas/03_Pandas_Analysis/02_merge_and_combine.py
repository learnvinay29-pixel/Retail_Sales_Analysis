import pandas as pd

# 1. Create DataFrames

# Create Customers DataFrame

customers = pd.DataFrame({
    "Customer ID": ["C001", "C002", "C003"],
    "Customer Name": ["John", "Sarah", "David"]
})


# Create Orders DataFrame

orders = pd.DataFrame({
    "Order ID": ["O101", "O102", "O103"],
    "Customer ID": ["C001", "C002", "C001"],
    "Sales": [500, 800, 300]
})


# 2. Inner Merge
print("\n--- Inner Merge ---")

inner_merge = pd.merge(
    customers,
    orders,
    on="Customer ID",
    how="inner"
)

print(inner_merge)


# 3. Left Merge
print("\n--- Left Merge ---")

left_merge = pd.merge(
    customers,
    orders,
    on="Customer ID",
    how="left"
)

print(left_merge)


# 4. Right Merge
print("\n--- Right Merge ---")

right_merge = pd.merge(
    customers,
    orders,
    on="Customer ID",
    how="right"
)

print(right_merge)


# 5. Outer Merge
print("\n--- Outer Merge ---")

outer_merge = pd.merge(
    customers,
    orders,
    on="Customer ID",
    how="outer"
)

print(outer_merge)


# 6. Vertical Concatenation
print("\n--- Vertical Concatenation ---")

january = pd.DataFrame({
    "Product": ["Chair", "Table"],
    "Sales": [500, 800]
})

february = pd.DataFrame({
    "Product": ["Phone", "Laptop"],
    "Sales": [1200, 2000]
})

vertical = pd.concat(
    [january, february],
    ignore_index=True
)

print(vertical)


# 7. Horizontal Concatenation
print("\n--- Horizontal Concatenation ---")

df1 = pd.DataFrame({
    "Product": ["Chair", "Table"]
})

df2 = pd.DataFrame({
    "Sales": [500, 800]
})

horizontal = pd.concat(
    [df1, df2],
    axis=1
)

print(horizontal)
