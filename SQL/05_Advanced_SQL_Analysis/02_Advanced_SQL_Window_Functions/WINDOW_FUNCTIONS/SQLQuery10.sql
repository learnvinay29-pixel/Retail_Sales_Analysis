--Business question: How much total sales does each customer generate, while keeping every transaction visible?

SELECT 
Order_ID,
Customer_Name,
SUM(Sales) OVER(PARTITION BY Customer_ID,Customer_Name) Customer_Total_Sales
FROM silver.Orders


