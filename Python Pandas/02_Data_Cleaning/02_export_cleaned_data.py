import pandas as pd

# ==========================================
# MODULE 13 - EXPORTING DATA
# ==========================================

# 1. Load original dataset

file_path = r"C:\Users\vinay\OneDrive\Documents\Data_analyst_course\PROJECT\DATASETS\sample_-_superstore-Orders.csv"

df = pd.read_csv(file_path)

# 2. Create a working copy

cleaned_df = df.copy()

# 3. Remove exact duplicate rows

cleaned_df = cleaned_df.drop_duplicates()

# 4. Clean text columns

text_columns = cleaned_df.select_dtypes(
    include="object"
).columns

for column in text_columns:
    cleaned_df[column] = (
        cleaned_df[column].str.strip()
    )

# 5. Convert date columns

cleaned_df["Order Date"] = pd.to_datetime(
    cleaned_df["Order Date"],
    errors="coerce"
)

cleaned_df["Ship Date"] = pd.to_datetime(
    cleaned_df["Ship Date"],
    errors="coerce"
)

# 6. Define output folder

output_folder = r"C:\Users\vinay\OneDrive\Documents\Data_analyst_course\PROJECT\Retail_Sales_Analysis\Python Pandas\04_Output"

# 7. Export CSV

cleaned_df.to_csv(
    output_folder + r"\cleaned_superstore.csv",
    index=False
)

# 8. Export Excel

cleaned_df.to_excel(
    output_folder + r"\cleaned_superstore.xlsx",
    index=False
)

print("CSV and Excel files exported successfully!")