--Calculate month-over-month growth

WITH MonthlySales AS 
(
	SELECT 
		YEAR(Order_Date) Sales_Year,
		MONTH(Order_Date) Sales_Month,
		SUM(Sales) Total_Sales
	FROM silver.Orders
	GROUP BY 
		YEAR(Order_Date),
		MONTH(Order_Date)
)

, SalesComparison AS (
	SELECT 
		Sales_Year,
		Sales_Month,
		Total_Sales,
		LAG(Total_Sales,1) OVER(ORDER BY Sales_Year,Sales_Month) Previous_Month_Sales
	FROM MonthlySales
)

SELECT 
	Sales_Year,
	Sales_Month,
	Total_Sales,
	Previous_Month_Sales,
	ROUND((Total_Sales-Previous_Month_Sales) * 100.0/NULLIF(Previous_Month_Sales,0),2) GG
FROM SalesComparison 
ORDER BY Sales_Year,Sales_Month