-- ================================================================
-- APEXPLANET TASK 3 — SQL BUSINESS INTELLIGENCE QUERIES
-- Dataset: Cleaned_Sales_Dataset.csv (SQLite)
-- ================================================================

-- Q01 Total Revenue
SELECT
            ROUND(SUM(Total_Sales), 2)       AS Total_Revenue,
            COUNT(DISTINCT Order_ID)         AS Total_Orders,
            COUNT(DISTINCT Customer_ID)      AS Total_Customers,
            ROUND(AVG(Total_Sales), 2)       AS Avg_Order_Value
        FROM sales;

-- Q02 Revenue By Category
SELECT
            Category,
            ROUND(SUM(Total_Sales), 2)                             AS Revenue,
            COUNT(Order_ID)                                        AS Orders,
            ROUND(SUM(Total_Sales)*100.0/(SELECT SUM(Total_Sales) FROM sales), 2) AS Revenue_Pct
        FROM sales
        GROUP BY Category
        ORDER BY Revenue DESC;

-- Q03 Top Products
SELECT
            Product,
            Category,
            ROUND(SUM(Total_Sales), 2) AS Revenue,
            COUNT(Order_ID)            AS Orders,
            ROUND(AVG(Unit_Price), 2)  AS Avg_Price
        FROM sales
        GROUP BY Product, Category
        ORDER BY Revenue DESC
        LIMIT 10;

-- Q04 Top Cities
SELECT
            City,
            ROUND(SUM(Total_Sales), 2) AS Revenue,
            COUNT(Order_ID)            AS Orders,
            COUNT(DISTINCT Customer_ID) AS Customers
        FROM sales
        WHERE City != 'Unknown'
        GROUP BY City
        ORDER BY Revenue DESC;

-- Q05 Top Customers
SELECT
            Customer_ID,
            Customer_Name,
            City,
            ROUND(SUM(Total_Sales), 2) AS Total_Spent,
            COUNT(Order_ID)            AS Total_Orders,
            ROUND(AVG(Total_Sales), 2) AS Avg_Order_Value
        FROM sales
        GROUP BY Customer_ID, Customer_Name, City
        ORDER BY Total_Spent DESC
        LIMIT 15;

-- Q06 Revenue By Month
SELECT
            Order_Year,
            Order_Month,
            ROUND(SUM(Total_Sales), 2)       AS Monthly_Revenue,
            COUNT(Order_ID)                   AS Orders,
            COUNT(DISTINCT Customer_ID)       AS Customers
        FROM sales
        GROUP BY Order_Year, Order_Month
        ORDER BY Order_Year, Order_Month;

-- Q07 Revenue By Gender
SELECT
            Gender,
            ROUND(SUM(Total_Sales), 2)                             AS Revenue,
            COUNT(Order_ID)                                        AS Orders,
            ROUND(AVG(Total_Sales), 2)                            AS Avg_Order_Value,
            ROUND(SUM(Total_Sales)*100.0/(SELECT SUM(Total_Sales) FROM sales), 2) AS Revenue_Pct
        FROM sales
        GROUP BY Gender
        ORDER BY Revenue DESC;

-- Q08 Revenue By Age Group
SELECT
            Age_Group,
            ROUND(SUM(Total_Sales), 2) AS Revenue,
            COUNT(Order_ID)            AS Orders,
            COUNT(DISTINCT Customer_ID) AS Customers,
            ROUND(AVG(Total_Sales), 2) AS Avg_Order_Value
        FROM sales
        GROUP BY Age_Group
        ORDER BY Revenue DESC;

-- Q09 Customer Segmentation
SELECT
            Segment,
            COUNT(Customer_ID)          AS Customer_Count,
            ROUND(SUM(Revenue), 2)      AS Total_Revenue,
            ROUND(AVG(Revenue), 2)      AS Avg_Revenue,
            ROUND(AVG(Orders), 2)       AS Avg_Orders,
            ROUND(AVG(AOV), 2)          AS Avg_AOV
        FROM customer_segments
        GROUP BY Segment
        ORDER BY Total_Revenue DESC;

-- Q10 Repeat Customers
SELECT
            Customer_ID,
            Customer_Name,
            COUNT(Order_ID)             AS Purchase_Count,
            ROUND(SUM(Total_Sales), 2)  AS Total_Spent,
            MIN(Order_Date)             AS First_Purchase,
            MAX(Order_Date)             AS Last_Purchase
        FROM sales
        GROUP BY Customer_ID, Customer_Name
        HAVING COUNT(Order_ID) >= 2
        ORDER BY Purchase_Count DESC, Total_Spent DESC
        LIMIT 20;

-- Q11 AOV By Category Gender
SELECT
            Category,
            Gender,
            ROUND(AVG(Total_Sales), 2)  AS Avg_Order_Value,
            ROUND(SUM(Total_Sales), 2)  AS Total_Revenue,
            COUNT(Order_ID)             AS Orders
        FROM sales
        GROUP BY Category, Gender
        ORDER BY Category, Avg_Order_Value DESC;

-- Q12 Weekly Pattern
SELECT
            Order_DayOfWeek,
            ROUND(SUM(Total_Sales), 2)  AS Revenue,
            COUNT(Order_ID)             AS Orders,
            ROUND(AVG(Total_Sales), 2)  AS Avg_Order_Value
        FROM sales
        GROUP BY Order_DayOfWeek
        ORDER BY Revenue DESC;

