--Customers with sales above average

WITH CustomerSales AS 
(
	SELECT 
		Customer_ID,
		Customer_Name,
		SUM(Sales) TOTAL_SALES
	FROM silver.Orders
	GROUP BY 
		Customer_ID,
		Customer_Name
)

SELECT *
FROM CustomerSales
WHERE TOTAL_SALES > (SELECT AVG(TOTAL_SALES) FROM CustomerSales) 
ORDER BY TOTAL_SALES DESC
