# Retail Sales Analysis

## 1. Project Overview

This project focuses on analyzing retail sales data to identify sales trends, profitability patterns, product performance, and regional business performance.

The objective is to transform raw retail data into meaningful business insights using data analysis and visualization tools.

## 2. Tools & Technologies

- Microsoft SQL Server
- Microsoft Excel
- Python (Pandas)
- Microsoft Power BI
- Git and GitHub

## 3. Project Objectives

- Analyze overall sales and profit performance.
- Identify top-performing product categories and sub-categories.
- Understand sales trends over time.
- Compare performance across regions and customer segments.
- Build an interactive dashboard to support business decision-making.

## 4. Dataset Description

- Dataset: Sample Superstore
- Total Records: 10,194
- Number of Columns: 21
- Data Type: Retail sales transaction data

## 5. Project Workflow

### 5.1 Data Exploration & Analysis — SQL

- Imported the retail sales dataset into Microsoft SQL Server.
- Explored the dataset structure, columns, and records.
- Performed data quality checks and handled a missing profit value.
- Used SQL queries, joins, CTEs, subqueries, and window functions.
- Analyzed sales, profit, products, categories, regions, and customer segments.
- Investigated and corrected one missing Profit value in the SQL dataset.

### 5.2 Data Analysis — Microsoft Excel

- Explored and analyzed the retail sales dataset.
- Used Excel functions and formulas to calculate key business metrics.
- Analyzed sales and profitability patterns.
- Compared product, category, and regional performance.

### 5.3 Data Analysis — Python (Pandas)

- Loaded and explored the dataset using Pandas.
- Inspected data types, missing values, and duplicate records.
- Performed data cleaning and preprocessing.
- Conducted exploratory data analysis.
- Calculated key sales and profit metrics.
- Analyzed product, category, customer, and regional performance.

### 5.4 Data Visualization — Power BI

- Imported and prepared the dataset using Power Query.
- Created DAX measures for key performance indicators.
- Designed an interactive sales dashboard.
- Created charts for category, sub-category, monthly, customer segment, and state-level analysis.
- Added slicers, cross-filtering, drill-through, and tooltips.

## 6. Key Business Insights

1. **Overall Sales Performance:** The dataset contains 10,194 records, with total sales of approximately $2,326,534.35 million and total profit of approximately $292,296.81.

2. **Top-Performing Category:** Technology recorded the highest sales among the product categories, with sales of approximately - $839,893.28.

3. **Top-Performing Sub-Category:** Chairs was the highest-selling sub-category, generating approximately $335,768.25 in sales.

4. **Business Analysis:** The project examined sales and profitability across different products, customer segments, regions, and time periods to understand business performance.

## 7. Power BI Dashboard

### Sales Overview

![Sales Overview Dashboard](Screenshots/sales_overview.png)

### Product Details

![Product Details Dashboard](Screenshots/product_details.png)

## 8. Project Structure

```text
Retail_Sales_Analysis/
│
├── SQL/
│   ├── 01_Understanding_Dataset/
│   ├── 02_Data_Exploration/
│   ├── 03_Data_Quality_Check/
│   ├── 04_Business_Analysis/
│   └── 05_Advanced_SQL_Analysis/
│
├── Excel/
│
├── Python Pandas/
│   ├── 01_Load_and_Explore/
│   ├── 02_Data_Cleaning/
│   ├── 03_Pandas_Analysis/
│   └── 04_Output/
│
├── Power BI/
│   └── Retail_Sales_Analysis.pbix
│
├── Screenshots/
│   ├── sales_overview.png
│   └── product_details.png
│
└── README.md
```

## 9. Conclusion

This project provided practical experience in the end-to-end data analysis process, from data exploration and cleaning to business analysis and dashboard development.

By using SQL, Excel, Python (Pandas), and Power BI, I transformed retail transaction data into meaningful insights and developed an interactive dashboard to support business decision-making.

