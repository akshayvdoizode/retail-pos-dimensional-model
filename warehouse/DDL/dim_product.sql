create table dim_product (
    product_key bigint generated always as identity primary key,
    product_id varchar(255) not null,
    product_name varchar(255) not null,
    department varchar(255),
    category varchar(255),
    package_type varchar(255),
    fat_content varchar(255),
    effective_from date not null,
    effective_to date,
    is_current boolean not null,
    constraint uk_product_nk unique (product_id, effective_from)
);


ALTER TABLE warehouse_schema.fact_sales_line
ADD CONSTRAINT fk_product
FOREIGN KEY (product_key)
REFERENCES warehouse_schema.dim_product(product_key);

