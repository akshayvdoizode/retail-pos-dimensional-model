import random
import uuid
from datetime import datetime, timedelta
import pandas as pd
import numpy as np

random.seed(42)
np.random.seed(42)

# -----------------------------
# CONFIG
# -----------------------------
NUM_PRODUCTS = 500
NUM_STORES = 10
NUM_CASHIERS = 50
NUM_PROMOTIONS = 20
NUM_TRANSACTIONS = 10000
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2023, 3, 31)

# -----------------------------
# HELPER FUNCTIONS
# -----------------------------
def random_date():
    delta = END_DATE - START_DATE
    return START_DATE + timedelta(days=random.randint(0, delta.days),
                                   minutes=random.randint(0, 1440))

def random_choice(lst):
    return random.choice(lst)

# -----------------------------
# PRODUCT MASTER (Operational)
# -----------------------------
departments = ["Bakery", "Frozen Foods", "Dairy", "Produce", "Snacks"]
categories = {
    "Bakery": ["Bread", "Cakes"],
    "Frozen Foods": ["Ice Cream", "Frozen Veg"],
    "Dairy": ["Milk", "Cheese"],
    "Produce": ["Fruits", "Vegetables"],
    "Snacks": ["Chips", "Biscuits"]
}

products = []
for i in range(NUM_PRODUCTS):
    dept = random_choice(departments)
    cat = random_choice(categories[dept])
    sku = f"SKU-{10000+i}"
    price = round(random.uniform(1, 20), 2)

    products.append({
        "product_id": sku,
        "product_name": f"{cat} Item {i}",
        "department": dept,
        "category": cat,
        "regular_price": price,
        "package_type": random_choice(["Box", "Bag", "Bottle"]),
        "fat_content": random_choice(["Regular", "Low Fat", "Non Fat"])
    })

products_df = pd.DataFrame(products)
products_df.to_csv("products.csv", index=False)

# -----------------------------
# STORES
# -----------------------------
stores = []
for i in range(NUM_STORES):
    stores.append({
        "store_id": f"STORE-{i}",
        "store_name": f"Store {i}",
        "city": random_choice(["Boston", "Chicago", "Austin"]),
        "state": random_choice(["MA", "IL", "TX"]),
        "region": random_choice(["North", "South"])
    })

stores_df = pd.DataFrame(stores)
stores_df.to_csv("stores.csv", index=False)

# -----------------------------
# CASHIERS
# -----------------------------
cashiers = []
for i in range(NUM_CASHIERS):
    cashiers.append({
        "cashier_id": f"CASH-{i}",
        "cashier_name": f"Cashier_{i}"
    })

cashiers_df = pd.DataFrame(cashiers)
cashiers_df.to_csv("cashiers.csv", index=False)

# -----------------------------
# PROMOTIONS
# -----------------------------
promotions = []
for i in range(NUM_PROMOTIONS):
    promotions.append({
        "promotion_id": f"PROMO-{i}",
        "promotion_name": f"Promo_{i}",
        "discount_pct": random_choice([0, 5, 10, 15, 20]),
        "media_type": random_choice(["TV", "Newspaper", "Online", "None"])
    })

promotions_df = pd.DataFrame(promotions)
promotions_df.to_csv("promotions.csv", index=False)

# -----------------------------
# TRANSACTIONS (Header)
# -----------------------------
transactions = []
transaction_items = []
transaction_payments = []

payment_methods = [
    {"code": "CASH", "channel": "IN_STORE"},
    {"code": "CREDIT_CARD", "channel": "POS_TERMINAL"},
    {"code": "UPI", "channel": "MOBILE"},
    {"code": "GIFT_CARD", "channel": "IN_STORE"}
]

for i in range(NUM_TRANSACTIONS):
    txn_id = str(uuid.uuid4())
    txn_date = random_date()
    store = random_choice(stores_df["store_id"].tolist())
    cashier = random_choice(cashiers_df["cashier_id"].tolist())

    transactions.append({
        "transaction_id": txn_id,
        "transaction_timestamp": txn_date,
        "store_id": store,
        "cashier_id": cashier
    })

    # Each transaction has 1–10 items
    num_items = random.randint(1, 10)
    total_amount = 0

    for _ in range(num_items):
        product = products_df.sample(1).iloc[0]
        quantity = random.randint(1, 5)

        promo = promotions_df.sample(1).iloc[0]
        discount = promo["discount_pct"]

        regular_price = product["regular_price"]
        net_price = round(regular_price * (1 - discount / 100), 2)

        extended_amount = round(quantity * net_price, 2)
        total_amount += extended_amount

        transaction_items.append({
            "transaction_id": txn_id,
            "product_id": product["product_id"],
            "promotion_id": promo["promotion_id"],
            "quantity": quantity,
            "regular_unit_price": regular_price,
            "discount_pct": discount,
            "net_unit_price": net_price,
            "extended_sales_amount": extended_amount
        })

    # Payment split (sometimes multi-method)
    remaining = total_amount
    methods_used = random.sample(payment_methods, random.randint(1, 2))
    for idx, method in enumerate(methods_used):
        if idx == len(methods_used) - 1:
            amount = round(remaining, 2)
        else:
            amount = round(random.uniform(0, remaining), 2)
            remaining -= amount

        transaction_payments.append({
            "transaction_id": txn_id,
            "payment_method": method,
            "payment_amount": amount
        })

transactions_df = pd.DataFrame(transactions)
transactions_df.to_csv("transactions.csv", index=False)

transaction_items_df = pd.DataFrame(transaction_items)
transaction_items_df.to_csv("transaction_items.csv", index=False)

transaction_payments_df = pd.DataFrame(transaction_payments)
transaction_payments_df.to_csv("transaction_payments.csv", index=False)

print("Raw operational data generated successfully.")