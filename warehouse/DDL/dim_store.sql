CREATE TABLE dim_store (
    store_key bigint generated always as identity primary key,
    store_id varchar(50) NOT NULL,
    store_name text,
    city text,
    state text,
    region text,
    state_city text,
    CONSTRAINT uk_store_nk UNIQUE (store_id)
);

ALTER TABLE warehouse_schema.fact_sales_line
ADD CONSTRAINT fk_store
FOREIGN KEY (store_key)
REFERENCES warehouse_schema.dim_store(store_key);