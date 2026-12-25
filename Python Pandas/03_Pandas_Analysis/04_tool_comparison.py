import pandas as pd

# Comparison of SQL, Excel and Pandas results

comparison = pd.DataFrame({
    "Metric": [
        "Total Sales",
        "Total Profit",
        "Sales by Category",
        "Sales by Region",
        "Monthly Sales"
    ],

    "SQL": [
        2326534.34983236,
        292716.813708261,
        "Verified separately",
        "Verified separately",
        "Verified separately"
    ],

    "Excel": [
        2326534.354,
        292296.8146,
        "Verified separately",
        "Verified separately",
        "Verified separately"
    ],

    "Pandas": [
        2326534.3543,
        292296.8146,
        "Verified separately",
        "Verified separately",
        "Verified separately"
    ]
})

print("\n========== SQL vs EXCEL vs PANDAS ==========")
print(comparison.to_string(index=False))