--Business question: Find customers who have placed more orders than the average number of orders per customer.

SELECT 
	Customer_ID,
	Customer_Name,
	COUNT(DISTINCT Order_ID) Total_Orders
FROM silver.Orders
GROUP BY 
	Customer_ID,
	Customer_Name
HAVING COUNT(DISTINCT Order_ID) > 
(
	SELECT 
		AVG(Order_Count * 1.0)
	FROM 
	(
		SELECT 
			Customer_ID,
			COUNT(DISTINCT Order_ID) Order_Count
		FROM silver.Orders
		GROUP BY Customer_ID
	) AS CustomerOrderCounts
)
ORDER BY Total_Orders DESC