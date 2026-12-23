--Question: Find all products whose total sales are greater than the average product sales.

WITH ProductSales AS 
(
	SELECT 
		Product_ID,
		Product_Name,
		SUM(Sales) TOTAL_SALES
	FROM silver.Orders
	GROUP BY 
		Product_ID,
		Product_Name
)

SELECT *
FROM ProductSales
WHERE TOTAL_SALES > (SELECT AVG(TOTAL_SALES) FROM ProductSales)
ORDER BY TOTAL_SALES DESC