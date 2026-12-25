import pandas as pd

# 1. Load dataset
file_path = r"C:\Users\vinay\OneDrive\Documents\Data_analyst_course\PROJECT\DATASETS\sample_-_superstore-Orders.csv"

df = pd.read_csv(file_path)
# print(df)

# Create a separate working copy(Keeping original data untouched)
cleaned_df = df.copy()


# 2. Check missing values
print("\n--- Missing Values ---")

print(cleaned_df.isnull().sum())


# 3. Missing value percentage
print("\n--- Missing Value Percentage ---")

missing_percentage = (
    cleaned_df.isnull().sum() / len(cleaned_df)
) * 100

print(missing_percentage)


# 4. Missing value report
missing_report = pd.DataFrame({
    "Missing Values": cleaned_df.isnull().sum(),
    "Missing Percentage": missing_percentage
})

print(missing_report)


# 5. Check exact duplicates
print("\n--- Duplicate Rows ---")

print(cleaned_df.duplicated().sum())


# 6. Remove exact duplicates
cleaned_df = cleaned_df.drop_duplicates()


# 7. Clean text columns
text_columns = cleaned_df.select_dtypes(
    include="object"
).columns

for column in text_columns:
    cleaned_df[column] = (
        cleaned_df[column].str.strip()
    )


# 8. Convert dates
cleaned_df["Order Date"] = pd.to_datetime(
    cleaned_df["Order Date"],
    errors="coerce"
)

cleaned_df["Ship Date"] = pd.to_datetime(
    cleaned_df["Ship Date"],
    errors="coerce"
)


# 9. Convert numerical columns
numeric_columns = ["Sales", "Profit", "Quantity", "Discount"]

for column in numeric_columns:
    cleaned_df[column] = pd.to_numeric(
        cleaned_df[column],
        errors="coerce"
    )


# 10. Check data types
print("\n--- Updated Data Types ---")

print(cleaned_df.dtypes)


# 11. Final missing value check
print("\n--- Final Missing Values ---")

print(cleaned_df.isnull().sum())


# 12. Final dataset information
print("\n--- Final Dataset Information ---")

cleaned_df.info()

print("\nOriginal Shape:", df.shape)
print("Cleaned Shape:", cleaned_df.shape)


