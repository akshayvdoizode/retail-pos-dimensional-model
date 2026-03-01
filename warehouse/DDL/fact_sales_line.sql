CREATE TABLE fact_sales_line (
    sales_key bigint generated always as identity primary key,
    -- Degenerate dimension
    transaction_id varchar(50) NOT NULL,
    -- Foreign Keys
    date_key int NOT NULL,
    product_key bigint NOT NULL,
    store_key bigint NOT NULL,
    cashier_key bigint NOT NULL,
    promotion_key bigint,
    -- Measures
    quantity numeric(10,2) NOT NULL,
    regular_unit_price numeric(12,2) NOT NULL,
    discount_amount numeric(12,2) NOT NULL,
    extended_net_amount numeric(14,2) NOT NULL
);
