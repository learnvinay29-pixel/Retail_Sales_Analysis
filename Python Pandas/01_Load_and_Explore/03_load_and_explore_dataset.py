import pandas as pd

# 1. Load dataset
file_path = r"C:\Users\vinay\OneDrive\Documents\Data_analyst_course\PROJECT\DATASETS\sample_-_superstore-Orders.csv"

df = pd.read_csv(file_path)

# 2. Display first and last rows
print(df.head(10))
print(df.tail(5))

# 3. Random sample
print(df.sample(5, random_state=42))

# 4. Dataset dimensions
print("Shape:", df.shape)
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 5. Column names
print(df.columns.tolist())

# 6. Data types
print(df.dtypes)

# 7. Dataset information
df.info()

# 8. Descriptive statistics
print(df.describe())
print(df.describe(include="object"))

# 9. Unique values
print(df["Category"].unique())

# 10. Number of unique values
print(df["Category"].nunique())


