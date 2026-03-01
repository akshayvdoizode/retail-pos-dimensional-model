SELECT COUNT(*) 
FROM retail_raw.transaction_items;

SELECT COUNT(*) 
FROM warehouse_schema.fact_sales_line;


SELECT SUM(extended_sales_amount)
FROM retail_raw.transaction_items;

SELECT SUM(extended_net_amount)
FROM warehouse_schema.fact_sales_line;


SELECT *
FROM warehouse_schema.fact_sales_line
WHERE product_key IS NULL
   OR store_key IS NULL
   OR cashier_key IS NULL
   OR date_key IS NULL;


SELECT dp.product_name,
       SUM(f.extended_net_amount) AS revenue
FROM warehouse_schema.fact_sales_line f
JOIN warehouse_schema.dim_product dp
  ON f.product_key = dp.product_key
JOIN warehouse_schema.dim_date d
  ON f.date_key = d.date_key
where
d.year = 2023
  AND d.quarter = 4
GROUP BY dp.product_name
ORDER BY revenue DESC
LIMIT 5;