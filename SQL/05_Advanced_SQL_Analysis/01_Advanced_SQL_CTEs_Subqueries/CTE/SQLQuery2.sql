--Business question: Which product categories generate more sales than the average category sales?

WITH CATEGORY_SALES AS 
(
	SELECT 
		Product_Name,
		Category,
		SUM(Sales) TOTAL_SALES
	FROM silver.Orders
	GROUP BY 
		Product_Name,
		Category
)

, AVERAGE_SALES AS 
(
	SELECT 
		AVG(TOTAL_SALES) AVG_SALE
	FROM CATEGORY_SALES
)

SELECT *
FROM CATEGORY_SALES
WHERE TOTAL_SALES> (SELECT AVG_SALE FROM AVERAGE_SALES )