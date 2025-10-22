# Define the class
class Product:
    def _init_(self, product_id, name, price, stock):
        self.id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def update_stock(self, quantity):
        self.stock += quantity

    def display(self):
        print(f"ID: {self.id}, Name: {self.name}, Price: {self.price}, Stock: {self.stock}")

# Create a product instance
product1 = Product(101, "Laptop", 999.99, 10)

# Display product info
product1.display()

# Update stock
product1.update_stock(5)

# Display updated product info
product1.display()
