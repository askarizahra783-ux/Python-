class ShoppingCart:
    def __init__(self):
        self.items = []
    def add_item(self, name, price):
        self.items.append({"name": name, "price": price})
    def calculate_total(self):
        return sum(item["price"] for item in self.items)
cart = ShoppingCart()
cart.add_item("ferari", 980000000)
cart.add_item("mazda3", 5600000)
print(f"Total: {cart.calculate_total()}")