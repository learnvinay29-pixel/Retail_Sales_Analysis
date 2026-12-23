--Business question: Which transactions are profitable and which are losing money?

SELECT 
	Order_ID,
	Product_Name,
	Sales,
	Profit,
	CASE 
		WHEN Profit > 0 THEN 'Profitable'
		WHEN Profit < 0 THEN 'Loss'
	END Profit_Status
FROM silver.Orders