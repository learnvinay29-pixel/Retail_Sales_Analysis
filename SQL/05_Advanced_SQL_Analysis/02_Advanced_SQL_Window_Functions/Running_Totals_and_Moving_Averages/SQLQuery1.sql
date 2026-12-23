--Business question: How do our sales accumulate throughout the year? 

WITH MonthlySales AS (
	SELECT 
		YEAR(Order_Date) Sales_Year,
		MONTH(Order_Date) Sales_Month,
		SUM(Sales) Total_Sales
	FROM silver.Orders
	GROUP BY 
		YEAR(Order_Date),
		MONTH(Order_Date)
)

SELECT 
	Sales_Year,
	Sales_Month,
	Total_Sales,
	SUM(Total_Sales) OVER(PARTITION BY Sales_Year ORDER BY Sales_Month ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) Running_Total
FROM MonthlySales 

