--Business question: What is the average sales value over the current month and the previous two months?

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
AVG(Total_Sales) OVER(PARTITION BY Sales_Year ORDER BY Sales_Month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
FROM MonthlySales