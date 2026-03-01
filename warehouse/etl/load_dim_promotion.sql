insert into dim_promotion (  
    promotion_id,
    promotion_name,
    discount_pct ,
    media_type
) select * from retail_raw.promotions p ;
