--Business question: What are the top 3 products in each category?

WITH ProductSales AS 
(
	SELECT 
		Product_Name,
		Category,
		SUM(Sales) Total_Sales
	FROM silver.Orders
	GROUP BY 
		Product_Name,
		Category
)

, ProductRanking AS 
(
SELECT *,
DENSE_RANK() OVER(PARTITION BY Category ORDER BY Total_Sales DESC) Product_Rank
FROM ProductSales
)

SELECT *
FROM ProductRanking
WHERE Product_Rank<=3
ORDER BY Category,Product_Rank