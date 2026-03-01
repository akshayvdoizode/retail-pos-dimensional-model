INSERT INTO fact_sales_line
(
    transaction_id,
    date_key,
    product_key,
    store_key,
    cashier_key,
    promotion_key,
    quantity,
    regular_unit_price,
    discount_amount,
    extended_net_amount
)
SELECT
    t.transaction_id,
    d.date_key,
    dp.product_key,
    ds.store_key,
    dc.cashier_key,
    pr.promotion_key,
    ti.quantity,
    ti.net_unit_price,
    regular_unit_price * ti.discount_pct/100 * quantity as discount_amount,
    ti.extended_sales_amount
FROM retail_raw.transaction_items ti
JOIN retail_raw.transactions t
    ON ti.transaction_id = t.transaction_id
JOIN warehouse_schema.dim_product dp
    ON dp.product_id = ti.product_id
   AND dp.is_current = true
JOIN warehouse_schema.dim_store ds
    ON ds.store_id = t.store_id
JOIN warehouse_schema.dim_cashier dc
    ON dc.cashier_id = t.cashier_id
LEFT JOIN warehouse_schema.dim_promotion pr
    ON pr.promotion_id = ti.promotion_id
JOIN warehouse_schema.dim_date d
  ON d.date_key =
     to_char((t.transaction_timestamp), 'YYYYMMDD')::int;