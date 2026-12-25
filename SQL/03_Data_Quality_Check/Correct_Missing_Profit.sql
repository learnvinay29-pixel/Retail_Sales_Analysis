-- Data Quality Correction
-- Correct missing Profit for ROW_ID 9944
-- Reference: Original Superstore CSV

-- Check the affected record
SELECT ROW_ID, ORDER_ID, Profit
FROM silver.Orders
WHERE ROW_ID = 9944

-- Correct missing Profit
UPDATE silver.Orders
SET Profit = -420.0000
WHERE ROW_ID = 9944
  AND Profit IS NULL

-- Verify correction
SELECT ROW_ID, ORDER_ID, Profit
FROM silver.Orders
WHERE ROW_ID = 9944

-- Validate total Profit
SELECT
    COUNT(*) AS Total_Rows,
    COUNT(Profit) AS Non_Null_Profit_Rows,
    SUM(Profit) AS Total_Profit
FROM silver.Orders