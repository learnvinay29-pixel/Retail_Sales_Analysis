--Group sales into categories


SELECT 
	CASE 
		WHEN Sales >= 1000 THEN 'HIGH'
		WHEN Sales >= 500  THEN 'MEDIUM'
		ELSE 'LOW'
	END Sales_Level,
	COUNT(*) Total_Records,
	SUM(Sales) Total_Sales
FROM silver.Orders
GROUP BY 
CASE 
	WHEN Sales >= 1000 THEN 'HIGH'
	WHEN Sales >= 500  THEN 'MEDIUM'
	ELSE 'LOW'
END
ORDER BY Total_Sales DESC