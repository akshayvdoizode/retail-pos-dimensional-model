

## Title

```
Retail POS Dimensional Model (Kimball-Based)
```

---

## 1. Project Overview

This project demonstrates a production-style implementation of a Kimball dimensional model for Retail POS analytics.

Business process modeled:
Retail point-of-sale transactions.

Grain:
One row per product per transaction (line-level fact).

---

## 2. Architecture

Explain layers clearly:

Raw Layer

* CSV-based simulated source data
* Loaded into `retail_raw` schema

Warehouse Layer

* Star schema in `warehouse_schema`
* Conformed dimensions
* Surrogate keys
* SCD Type 2 on Product
* Fact table with additive measures

Validation Layer

* Row count reconciliation
* Revenue reconciliation
* Null foreign key checks

---

## 3. Star Schema Design

Explain:

Fact: `fact_sales_line`

* Grain: product per transaction
* Measures: quantity, regular_unit_price, discount_amount, extended_net_amount

Dimensions:

* dim_product (SCD2)
* dim_store (Type 1)
* dim_cashier (Type 1)
* dim_promotion (Type 1)
* dim_date (pre-generated calendar dimension)

---

## 4. Key Modeling Concepts Demonstrated

* Explicit grain definition
* Fully additive vs non-additive measures
* Surrogate key lookups
* SCD Type 2 effective date joins
* Fact-to-fact separation (sales vs payment)
* Date dimension generation
* Reconciliation validation

This section matters. Recruiters scan this.

---

## 5. How to Run

Keep it simple:

```bash
docker compose up -d
pip install -r requirements.txt
python run_pipeline.py
```

Explain what happens:

1. Raw schema created
2. Raw data loaded
3. Warehouse tables created
4. Dimensions loaded
5. Fact loaded
6. Validation executed

---

## 6. Future Enhancements

* Incremental loading
* Late arriving dimensions
* Returns handling
* Payment fact integration
* dbt transformation layer
