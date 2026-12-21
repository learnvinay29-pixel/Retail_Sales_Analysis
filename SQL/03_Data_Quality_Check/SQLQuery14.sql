SELECT 
	Order_ID,
	Product_ID,
	COUNT(*) OCCURENCES
FROM silver.Orders
GROUP BY 
	Order_ID,
	Product_ID
HAVING COUNT(*)>1