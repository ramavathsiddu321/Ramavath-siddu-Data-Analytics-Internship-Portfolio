-- 1. Top 5 Products by Revenue
SELECT Product, Category, ROUND(SUM(Total_Sales), 2) AS Total_Revenue, SUM(Quantity) AS Units_Sold
            FROM orders
            GROUP BY Product, Category
            ORDER BY Total_Revenue DESC
            LIMIT 5;

-- 2. Monthly Sales Trends
SELECT Order_Month, COUNT(Order_ID) AS Total_Orders, ROUND(SUM(Total_Sales), 2) AS Monthly_Revenue
            FROM orders
            GROUP BY Order_Month
            ORDER BY Order_Month ASC;

-- 3. Top Performing Cities (Join Example)
SELECT c.City, COUNT(o.Order_ID) AS Total_Orders, ROUND(SUM(o.Total_Sales), 2) AS City_Revenue
            FROM orders o
            JOIN customers c ON o.Customer_ID = c.Customer_ID
            GROUP BY c.City
            ORDER BY City_Revenue DESC;

-- 4. Category Performance
SELECT Category, COUNT(Order_ID) AS Order_Count, ROUND(AVG(Total_Sales), 2) AS Avg_Order_Value
            FROM orders
            GROUP BY Category
            ORDER BY Avg_Order_Value DESC;

-- 5. Customer Spending Behavior (Top 5)
SELECT c.Customer_ID, c.Customer_Name, COUNT(o.Order_ID) AS Purchases, ROUND(SUM(o.Total_Sales), 2) AS LTV
            FROM orders o
            JOIN customers c ON o.Customer_ID = c.Customer_ID
            GROUP BY c.Customer_ID, c.Customer_Name
            ORDER BY LTV DESC
            LIMIT 5;

-- 6. Age-Group Analysis
SELECT c.Age_Group, c.Gender, ROUND(SUM(o.Total_Sales), 2) AS Total_Revenue
            FROM orders o
            JOIN customers c ON o.Customer_ID = c.Customer_ID
            GROUP BY c.Age_Group, c.Gender
            ORDER BY c.Age_Group ASC, Total_Revenue DESC;

-- 7. Revenue by Weekday
SELECT Order_DayOfWeek, COUNT(Order_ID) AS Volume, ROUND(SUM(Total_Sales), 2) AS Revenue
            FROM orders
            GROUP BY Order_DayOfWeek
            ORDER BY Revenue DESC;

