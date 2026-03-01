insert into dim_product
(
    product_id,
    product_name,
    department,
    category,
    package_type,
    fat_content,
    effective_from,
    effective_to,
    is_current
)
select 
    p.product_id,
    p.product_name,
    p.department,
    p.category,
    p.package_type,
    p.fat_content,
    coalesce(min(t.transaction_timestamp), current_date) as effective_from,
    null as effective_to,
    true as is_current
from retail_raw.products p
left join retail_raw.transaction_items ti 
    on p.product_id = ti.product_id
left join retail_raw.transactions t 
    on ti.transaction_id = t.transaction_id
group by 
    p.product_id,
    p.product_name,
    p.department,
    p.category,
    p.package_type,
    p.fat_content