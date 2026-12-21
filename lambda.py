products = [
    {"name": "Laptop", "price": 30000000},
    {"name": "Mouse", "price": 500000},
    {"name": "Keyboard", "price": 1500000},
    {"name": "Monitor", "price": 8000000},
    {"name": "makbok", "price": 2500000},
    {"name": "kif", "price": 650000}
]
sorted_products = sorted(
    products,
    key=lambda product: product["price"]
)
for product in sorted_products:
    print(product)