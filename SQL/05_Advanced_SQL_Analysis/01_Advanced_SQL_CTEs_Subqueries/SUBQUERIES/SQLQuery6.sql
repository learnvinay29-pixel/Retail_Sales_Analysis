--EXISTS:

SELECT 
Customer_ID,
Customer_Name
FROM silver.Orders o
WHERE EXISTS (
SELECT 1
FROM silver.Orders p
WHERE O.Customer_ID = P.Customer_ID AND Profit<0
)
