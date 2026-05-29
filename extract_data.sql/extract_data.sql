-- PROJECT: SQL & Python Data Analysis for DojoWorks Client Reports
-- OBJECTIVE: Extract key business metrics for global stakeholders
-- AUTHOR: Data Engineering & Analytics Team
-- -------------------------------------------------------------

-- 1. Extracting overall monthly performance and order volumes
SELECT 
    DATE_FORMAT(order_date, '%Y-%m') AS order_month,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales_amount), 2) AS total_revenue,
    ROUND(AVG(sales_amount), 2) AS average_order_value
FROM 
    client_sales_data
WHERE 
    order_status = 'Completed'
GROUP BY 
    1
ORDER BY 
    order_month DESC;

-- 2. Identifying top-performing product categories by revenue
SELECT 
    product_category,
    COUNT(order_id) AS items_sold,
    ROUND(SUM(sales_amount), 2) AS category_revenue,
    ROUND((SUM(sales_amount) / (SELECT SUM(sales_amount) FROM client_sales_data WHERE order_status = 'Completed')) * 100, 2) AS revenue_contribution_pct
FROM 
    client_sales_data
WHERE 
    order_status = 'Completed'
GROUP BY 
    product_category    
ORDER BY 
    category_revenue DESC
LIMIT 10;