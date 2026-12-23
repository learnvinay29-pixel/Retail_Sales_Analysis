--Analysis 2: Find products generating losses

WITH ProductProfit AS 
(
	SELECT 
		Product_Name,
		Category,
		SUM(Sales) Total_Sales,
		SUM(Profit) Total_Profit
	FROM silver.Orders
	GROUP BY 
		Product_Name,
		Category
)

SELECT 
	Product_Name,
	Category,
	Total_Sales,
	Total_Profit,
	RANK() OVER(ORDER BY Total_Profit ASC) Loss_Rank
FROM ProductProfit
WHERE Total_Profit<0
