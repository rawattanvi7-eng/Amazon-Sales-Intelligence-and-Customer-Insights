create database ecommerce_analysis;
use ecommerce_analysis;
DROP TABLE IF EXISTS amazon_sales;

CREATE TABLE amazon_sales (
    Order_ID TEXT,
    Date TEXT,
    Status TEXT,
    Fulfillment TEXT,
    Sales_Channel TEXT,
    ship_service_level TEXT,
    Style TEXT,
    SKU TEXT,
    Category TEXT,
    Size TEXT,
    ASIN TEXT,
    Courier_Status TEXT,
    Qty BIGINT,
    currency TEXT,
    Amount DOUBLE PRECISION,
    ship_city TEXT,
    ship_state TEXT,
    ship_postal_code DOUBLE PRECISION,
    ship_country TEXT,
    promotion_ids TEXT,
    B2B BOOLEAN,
    fulfilled_by TEXT,
    Unnamed_22 BOOLEAN
);
ALTER TABLE amazon_sales
DROP COLUMN Unnamed_22;

-- BASIC DATA CHECK (SANITY)
SELECT COUNT(*) AS total_orders
FROM amazon_sales;
SELECT * FROM amazon_sales LIMIT 10;

-- Null and Data Quality Checks
SELECT SUM(CASE WHEN Amount IS NULL THEN 1 ELSE 0 END) AS null_amount,
SUM(CASE WHEN Qty IS NULL THEN 1 ELSE 0 END) AS null_qty,
SUM(CASE WHEN Category IS NULL THEN 1 ELSE 0 END) AS null_category
FROM amazon_sales;


-- REVENUE BY CATEGORY
SELECT Category, SUM(Amount) AS revenue
FROM amazon_sales
WHERE Status = 'Shipped'
GROUP BY Category
ORDER BY revenue DESC;

-- TOP 5 SELLING CATEGORIES
SELECT Category, SUM(Qty) AS total_quantity
FROM amazon_sales
WHERE Status = 'Shipped'
GROUP BY Category
ORDER BY total_quantity DESC LIMIT 5;

-- MONTHLY REVENUE TREND
SELECT DATE_FORMAT(DATE(Order_Date), '%Y-%m-01') AS month, SUM(Amount) AS revenue
FROM amazon_sales
WHERE Status = 'Shipped'
GROUP BY DATE_FORMAT(DATE(Order_Date), '%Y-%m-01')
ORDER BY month;

-- AVERAGE ORDER VALUE(AOV)
SELECT SUM(Amount) / COUNT(DISTINCT "Order_ID") AS avg_order_value
FROM amazon_sales
WHERE Status = 'Shipped';

-- CITY WISE REVENUE
SELECT ship_city,
       SUM(Amount) AS revenue
FROM amazon_sales
WHERE Status = 'Shipped'
GROUP BY ship_city
ORDER BY revenue DESC
LIMIT 10;

-- CANCELLED ORDER PERCENTAGE
SELECT ROUND(100.0 * COUNT(CASE WHEN Status = 'Cancelled' THEN 1 END) / COUNT(*),2) AS cancelled_percentage
FROM amazon_sales;









