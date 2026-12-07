class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def sell(self, quantity):
        if quantity > self.stock:
            print("Not enough stock!")
        else:
            self.stock -= quantity
            print(f"Sold {quantity} of {self.name}. Remaining stock: {self.stock}")

phone = Product("iPhone", 800, 10)

phone.sell(3)
phone.sell(15)