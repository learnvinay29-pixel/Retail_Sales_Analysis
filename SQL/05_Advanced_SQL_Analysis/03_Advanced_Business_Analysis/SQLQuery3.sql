--Analysis 1: Find customers who generate above-average revenue

WITH CustomerSales AS 
(
	SELECT 
		Customer_ID,
		Customer_Name,
		SUM(Sales) Total_Sales
	FROM silver.Orders
	GROUP BY 
		Customer_ID,
		Customer_Name
)

,CustomerAverage  AS 
(
	SELECT 
		AVG(Total_Sales) Average_Sales
	FROM CustomerSales 
)

SELECT 
	Customer_ID,
	Customer_Name,
	Total_Sales,
	CASE 
		WHEN Total_Sales > (SELECT Average_Sales FROM CustomerAverage ) THEN 'Above Average'
		WHEN Total_Sales < (SELECT Average_Sales FROM CustomerAverage ) THEN 'Below Average'
	END Customer_Segment
FROM CustomerSales  
ORDER BY Total_Sales DESC
