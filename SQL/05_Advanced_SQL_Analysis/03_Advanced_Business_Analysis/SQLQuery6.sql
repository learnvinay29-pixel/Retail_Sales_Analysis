--Analysis 4: Compare sales and profit by region

WITH Regional_Sales_Profit AS (
SELECT
Region,
SUM(Sales) Total_Sales,
SUM(Profit) Total_Profit
FROM silver.Orders
GROUP BY 
Region
)

SELECT 
Region,
Total_Sales,
Total_Profit,
CONCAT(ROUND((Total_Profit*100.0/NULLIF(Total_Sales,0)),2),' ','%') Profit_Margin_Percentage
FROM Regional_Sales_Profit
ORDER BY Total_Profit DESC

