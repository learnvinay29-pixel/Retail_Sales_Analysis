--Business question: How did monthly sales change compared with the previous month?

WITH MonthlySales  AS 
(
	SELECT 
		YEAR(Order_Date) Sales_Year,
		MONTH(Order_Date) Sales_Month,
		SUM(Sales) Total_Sales
	FROM silver.Orders
	GROUP BY 
		MONTH(Order_Date),
		YEAR(Order_Date)
)

SELECT *,
LAG(Total_Sales,1) OVER(ORDER BY Sales_Year,Sales_Month) Previous_Month_Sales
FROM MonthlySales
