import psycopg2
from psycopg2.extras import execute_batch
import pandas as pd

products_df = pd.read_csv("data-generation/data/products.csv")
stores_df = pd.read_csv("data-generation/data/stores.csv")
cashiers_df = pd.read_csv("data-generation/data/cashiers.csv")
promotions_df = pd.read_csv("data-generation/data/promotions.csv")
transactions_df = pd.read_csv("data-generation/data/transactions.csv")
transaction_items_df = pd.read_csv("data-generation/data/transaction_items.csv")
transaction_payments_df = pd.read_csv("data-generation/data/transaction_payments.csv")

# Convert timestamp properly
transactions_df["transaction_timestamp"] = pd.to_datetime(
    transactions_df["transaction_timestamp"]
)
# DB connection
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="retail_db",
    user="retail_user",
    password="retail_pass"
)

conn.autocommit = True
cur = conn.cursor()

# -----------------------------
# CREATE RAW TABLES (if not exist)
# -----------------------------

cur.execute("DROP SCHEMA IF EXISTS retail_raw CASCADE;")
cur.execute("CREATE SCHEMA retail_raw;")
cur.execute("""
CREATE SCHEMA IF NOT EXISTS retail_raw;
SET search_path TO retail_raw;
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id VARCHAR(50) PRIMARY KEY,
    product_name TEXT,
    department TEXT,
    category TEXT,
    regular_price NUMERIC(10,2),
    package_type TEXT,
    fat_content TEXT
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS stores (
    store_id VARCHAR(50) PRIMARY KEY,
    store_name TEXT,
    city TEXT,
    state TEXT,
    region TEXT
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS cashiers (
    cashier_id VARCHAR(50) PRIMARY KEY,
    cashier_name TEXT
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS promotions (
    promotion_id VARCHAR(50) PRIMARY KEY,
    promotion_name TEXT,
    discount_pct NUMERIC(5,2),
    media_type TEXT
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id UUID PRIMARY KEY,
    transaction_timestamp TIMESTAMP,
    store_id VARCHAR(50),
    cashier_id VARCHAR(50)
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS transaction_items (
    transaction_id UUID,
    product_id VARCHAR(50),
    promotion_id VARCHAR(50),
    quantity INTEGER,
    regular_unit_price NUMERIC(10,2),
    discount_pct NUMERIC(5,2),
    net_unit_price NUMERIC(10,2),
    extended_sales_amount NUMERIC(12,2)
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS transaction_payments (
    transaction_id UUID,
    payment_method TEXT,
    payment_amount NUMERIC(12,2)
);
""")

# -----------------------------
# INSERT DATA (FAST BATCH)
# -----------------------------

def batch_insert(table, df):
    columns = list(df.columns)
    values = [tuple(x) for x in df.to_numpy()]
    insert_sql = f"""
        INSERT INTO retail_raw.{table} ({','.join(columns)})
        VALUES ({','.join(['%s'] * len(columns))})
    """
    execute_batch(cur, insert_sql, values, page_size=1000)

print("Inserting products...")
batch_insert("products", products_df)

print("Inserting stores...")
batch_insert("stores", stores_df)

print("Inserting cashiers...")
batch_insert("cashiers", cashiers_df)

print("Inserting promotions...")
batch_insert("promotions", promotions_df)

print("Inserting transactions...")
batch_insert("transactions", transactions_df)

print("Inserting transaction_items...")
batch_insert("transaction_items", transaction_items_df)

print("Inserting transaction_payments...")
batch_insert("transaction_payments", transaction_payments_df)

cur.close()
conn.close()

print("Data inserted successfully.")