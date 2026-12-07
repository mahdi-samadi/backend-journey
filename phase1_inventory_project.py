class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock
    def sell(self, quantity):
        if quantity <= 0:
            print("Quantity must be positive.")
        elif quantity > self.stock:
            print("Not enough stock!")
        else:
            self.stock -= quantity
            print("success")
    def restock(self, quantity):
        if quantity > 0:
            self.stock += quantity
        return self.stock


class Inventory:
    def __init__(self):
        self.products = []
    def add_product(self, product):
         self.products.append(product)
    def show_all_products(self):
        for product in self.products:
            print(f"Name: {product.name} | Price: {product.price} | Stock: {product.stock}")
    def find_product(self, name):
        for product in self.products:
            if product.name == name:
                return product
        return None
    def total_inventory_value(self):
        total = 0
        for product in self.products:
            total += product.price * product.stock
        return total


laptop = Product('Laptop', 1000, 10)
mouse = Product('mouse', 500,50)
warehouse = Inventory()
warehouse.add_product(laptop)
warehouse.add_product(mouse)
warehouse.show_all_products()
found_laptop = warehouse.find_product("Laptop")
if found_laptop:
    found_laptop.sell(2)
    found_laptop.restock(5)

print(f"Total value: {warehouse.total_inventory_value()}")
warehouse.find_product('laptop')
warehouse.total_inventory_value()