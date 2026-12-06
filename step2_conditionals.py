is_active = False
stock = 100
requested_quantity = 10
Remaining_stock = stock - requested_quantity

if not is_active:
    print("Product is not active.")
elif requested_quantity > stock:
    print("Not enough stock.")
else:
    print(f"Order confirmed! Remaining stock: {Remaining_stock}")
