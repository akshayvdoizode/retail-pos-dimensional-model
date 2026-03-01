CREATE TABLE dim_cashier (
    cashier_key bigint generated always as identity primary key,
    cashier_id varchar(50) NOT NULL,
    cashier_name text,
    hire_date date,
    termination_date date,
    CONSTRAINT uk_cashier UNIQUE (cashier_id)
);


ALTER TABLE warehouse_schema.fact_sales_line
ADD CONSTRAINT fk_cashier
FOREIGN KEY (cashier_key)
REFERENCES warehouse_schema.dim_cashier(cashier_key);

