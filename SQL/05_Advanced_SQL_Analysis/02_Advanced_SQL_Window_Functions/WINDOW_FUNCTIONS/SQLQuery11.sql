--Compare GROUP BY and PARTITION BY

--USING GROUP BY:-
SELECT 
Customer_Name,
SUM(Sales) Customer_Total_Sales
FROM silver.Orders
GROUP BY 
Customer_Name


--USING PARTITION BY
SELECT 
Order_ID,
Customer_Name,
Sales,
SUM(Sales) OVER(PARTITION BY Customer_ID,Customer_Name) Customer_Total_Sales
FROM silver.Orders

