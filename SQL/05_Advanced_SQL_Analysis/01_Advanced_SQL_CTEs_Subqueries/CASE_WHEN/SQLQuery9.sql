--Conditional aggregation

SELECT 
	Region,
	SUM
	(
		CASE 
		WHEN Category = 'Furniture' THEN Sales
		ELSE 0
		END 
	) Furniture_Sales,
	SUM
	(
		CASE 
		WHEN Category = 'Technology' THEN Sales
		ELSE 0
		END 
	) Technology_Sales,
	SUM
	(
		CASE 
		WHEN Category = 'Office Supplies' THEN Sales
		ELSE 0
		END 
	) Office_Supplies_Sales
FROM silver.Orders
GROUP BY Region
