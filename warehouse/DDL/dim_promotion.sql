CREATE TABLE dim_promotion (
    promotion_key bigint generated always as identity primary key,
    promotion_id varchar(50) NOT NULL,
    promotion_name text,
    discount_pct numeric(5,2),
    media_type text,
    CONSTRAINT uk_promotion UNIQUE (promotion_id)
);

ALTER TABLE warehouse_schema.fact_sales_line
ADD CONSTRAINT fk_promotion
FOREIGN KEY (promotion_key)
REFERENCES warehouse_schema.dim_promotion(promotion_key);