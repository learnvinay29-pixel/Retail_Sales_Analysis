import pandas as pd

# 1. Load dataset
file_path = r"C:\Users\vinay\OneDrive\Documents\Data_analyst_course\PROJECT\DATASETS\sample_-_superstore-Orders.csv"

df = pd.read_csv(file_path)


# 2. Selecting columns
print("\n--- Single Column ---")

print(df["Sales"])


print("\n--- Multiple Columns ---")

print(df[["Product Name", "Category", "Sales"]])


# 3. Filtering using conditions
print("\n--- Sales Greater Than 1000 ---")

high_sales = df[df["Sales"] > 1000]

print(high_sales)


# 4. AND condition
print("\n--- Sales > 1000 AND Profit > 100 ---")

result_and = df[
    (df["Sales"] > 1000) &
    (df["Profit"] > 100)
]

print(result_and)


# 5. OR condition
print("\n--- East OR West Region ---")

result_or = df[
    (df["Region"] == "East") |
    (df["Region"] == "West")
]

print(result_or)


# 6. NOT condition
print("\n--- Excluding East Region ---")

result_not = df[
    ~(df["Region"] == "East")
]

print(result_not)


# 7. isin()
print("\n--- East, West and Central Regions ---")

result_isin = df[
    df["Region"].isin(["East", "West", "Central"])
]

print(result_isin)


# 8. str.contains()
print("\n--- Products Containing Chair ---")

result_contains = df[
    df["Product Name"].str.contains(
        "Chair",
        case=False,
        na=False
    )
]

print(result_contains)


# 9. loc
print("\n--- Using loc ---")

print(df.loc[0, "Sales"])

print(df.loc[
    0,
    ["Product Name", "Category", "Sales"]
])


# 10. iloc
print("\n--- Using iloc ---")

print(df.iloc[0, 0])

print(df.iloc[0:5, 0:3])


# 11. loc with conditions
print("\n--- Filter and Select Columns ---")

result_loc = df.loc[
    df["Sales"] > 1000,
    ["Product Name", "Category", "Sales"]
]

print(result_loc)

