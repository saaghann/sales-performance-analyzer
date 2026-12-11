
import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)    

products = {
    "Laptop": ("Electronics", 45000, 85000),
    "Mobile": ("Electronics", 10000, 40000),
    "Headphones": ("Accessories", 500, 5000),
    "Keyboard": ("Accessories", 500, 3000),
    "Chair": ("Furniture", 3000, 12000),
    "Table": ("Furniture", 4000, 15000),
    "Shoes": ("Fashion", 800, 5000),
    "T-Shirt": ("Fashion", 300, 1500),
    "Watch": ("Accessories", 1000, 10000),
    "Refrigerator": ("Appliances", 15000, 45000)
}

regions = ["East", "West", "North", "South", "Central"]

records = []
start_date = datetime(2025, 1, 1)

for i in range(1, 10001):
    product = random.choice(list(products.keys()))
    category, min_price, max_price = products[product]

    quantity = random.randint(1, 10)
    unit_price = random.randint(min_price, max_price)
    sales = quantity * unit_price

    order_date = start_date + timedelta(
        days=random.randint(0, 730)
    )

    records.append({
        "Order_ID": f"ORD{i:05d}",
        "Date": order_date.strftime("%Y-%m-%d"),
        "Product": product,
        "Category": category,
        "Quantity": quantity,
        "Unit_Price": unit_price,
        "Region": random.choice(regions),
        "Sales": sales
    })

df = pd.DataFrame(records)

df.to_csv("data/sales.csv", index=False)

print("Sales dataset generated successfully!")
print("Total records:", len(df))
print(df.head())
