--Total sales by categoSry

WITH CATEGORY_SALES AS 
(
	SELECT 
		Category,
		SUM(Sales) TOTAL_SALES
	FROM silver.Orders
	GROUP BY Category
)

SELECT *
FROM CATEGORY_SALES