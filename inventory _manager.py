from product import Product
from inventory_manager import InventoryManager  # if you saved InventoryManager in this file

# Create inventory manager
inventory = InventoryManager()

# Add products
product1 = Product(101, "Laptop", 999.99, 10)
product2 = Product(102, "Smartphone", 499.99, 25)

inventory.add_product(product1)
inventory.add_product(product2)

# List products
print("Current Inventory:")
inventory.list_products()

# Update stock
inventory.update_product_stock(101, 5)

# Remove a product
inventory.remove_product(102)

# List updated inventory
print("\nUpdated Inventory:")
inventory.list_products()

