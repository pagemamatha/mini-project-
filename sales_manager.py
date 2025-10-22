# sales_system.py

# Define custom exception
class OutOfStockError(Exception):
    pass

# Define the Sale class
class Sale:
    def _init_(self, sale_id, product_id, quantity, price_per_unit):
        self.sale_id = sale_id
        self.product_id = product_id
        self.quantity = quantity
        self.price_per_unit = price_per_unit
        self.total_price = quantity * price_per_unit

# Define a Product class
class Product:
    def _init_(self, product_id, name, stock, price):
        self.product_id = product_id
        self.name = name
        self.stock = stock
        self.price = price

    def update_stock(self, amount):
        self.stock += amount

# Define an InventoryManager class
class InventoryManager:
    def _init_(self):
        self.products = {}

    def add_product(self, product):
        self.products[product.product_id] = product

    def get_product(self, product_id):
        return self.products.get(product_id)

# Define the SalesManager class
class SalesManager:
    def _init_(self, inventory_manager):
        self.sales = []
        self.inventory_manager = inventory_manager
        self.next_sale_id = 1

    def record_sale(self, product_id, quantity):
        product = self.inventory_manager.get_product(product_id)

        if not product:
            print("Product not found.")
            return

        if product.stock < quantity:
            raise OutOfStockError(f"Insufficient stock for product '{product.name}'.")

        sale = Sale(self.next_sale_id, product_id, quantity, product.price)
        self.sales.append(sale)
        product.update_stock(-quantity)
        self.next_sale_id += 1
        print(f"Sale recorded: {quantity} x {product.name} = ${sale.total_price:.2f}")

# === TESTING THE SYSTEM ===

# Create inventory and add a product
inventory = InventoryManager()
inventory.add_product(Product(product_id=1, name="Laptop", stock=5, price=1200.00))
inventory.add_product(Product(product_id=2, name="Mouse", stock=10, price=25.00))

# Create SalesManager
sales_manager = SalesManager(inventory)

# Record some sales
try:
    sales_manager.record_sale(1, 2)  # Selling 2 Laptops
    sales_manager.record_sale(2, 5)  # Selling 5 Mice
    sales_manager.record_sale(1, 4)  # This should raise OutOfStockError
except OutOfStockError as e:
    print(f"Error: {e}")

