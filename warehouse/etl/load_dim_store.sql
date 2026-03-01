insert into warehouse_schema.dim_store(
store_id,
store_name,
city,
state,
region,
state_city 
)
select store_id,
store_name,
city,
state,
region,state||city as state_city from retail_raw.stores s 