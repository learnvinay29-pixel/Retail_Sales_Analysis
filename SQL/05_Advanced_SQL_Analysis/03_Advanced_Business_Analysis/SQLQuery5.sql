--Analysis 3: Find repeat customers

SELECT 
Customer_ID,
Customer_Name,
COUNT(DISTINCT Order_ID) Total_Orders,
SUM(Sales) Total_Sales
FROM silver.Orders
GROUP BY 
Customer_ID,
Customer_Name
HAVING COUNT(DISTINCT Order_ID)>1
ORDER BY Total_Orders DESC