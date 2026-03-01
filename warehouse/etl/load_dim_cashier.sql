insert into  warehouse_schema.dim_cashier(
    cashier_id,
    cashier_name,
    hire_date,
    termination_date
) select *,null as hire_date,null as termination_date from retail_raw.cashiers c 