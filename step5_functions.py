def calculate_cart_total(cart):
    total_price = 0
    for item in cart:
        if item["in_stock"]:
            total_price += item["price"]
    return total_price

carts = [
    [{"name": "Phone", "price": 500, "in_stock": True}, {"name": "Charger", "price": 30, "in_stock": True}],
    [{"name": "Case", "price": 20, "in_stock": False}]
]
total_1 = calculate_cart_total(carts[0])
total_2 = calculate_cart_total(carts[1])
print(total_1 , total_2)