cart = [
    {"name": "Phone", "price": 500, "in_stock": True},
    {"name": "Case", "price": 20, "in_stock": False},
    {"name": "Charger", "price": 30, "in_stock": True},
    {"name": "Headphones", "price": 150, "in_stock": True}
]

total_price = 0
for item in cart:
    if item["in_stock"]:
        total_price += item["price"]
    else:
        print(f"Skipping {item['name']} (out of stock)")

print(f"Total price: {total_price}")
