--Find the top 5 customers by sales(Identify your most valuable customers.)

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

, CustomerRanking AS 
(
	SELECT 
		*,
		DENSE_RANK() OVER(ORDER BY Total_Sales DESC) Sales_Rank
	FROM CustomerSales 
)

SELECT *
FROM CustomerRanking
WHERE Sales_Rank <=5
ORDER BY Sales_Rank