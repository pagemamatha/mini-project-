class OutOfStockError(Exception):
    pass


def inventory_report(inventory_manager):
    print("\n--- Inventory Report ---")
    for product in inventory_manager.products.values():
        status = "Low Stock" if product.stock < 5 else "In Stock"
        print(f"{product.name}: {product.stock} units ({status})")


def sales_report(sales_manager):
    print("\n--- Sales Report ---")
    total_sales = 0
    product_sales = {}

    for sale in sales_manager.sales:
        total_sales += sale.total_price
        product_sales[sale.product_id] = product_sales.get(sale.product_id, 0) + sale.quantity

    print(f"Total Sales: ${total_sales}")
    if product_sales:
        most_sold = max(product_sales, key=product_sales.get)
        print(f"Most Sold Product ID: {most_sold} (Quantity: {product_sales[most_sold]})")
    else:
        print("No sales yet.")


# Dummy classes to simulate the needed structure

class Product:
    def _init_(self, name, stock):
        self.name = name
        self.stock = stock


class Sale:
    def _init_(self, product_id, quantity, total_price):
        self.product_id = product_id
        self.quantity = quantity
        self.total_price = total_price


class InventoryManager:
    def _init_(self):
        self.products = {
            1: Product("Apples", 10),
            2: Product("Bananas", 3),
            3: Product("Oranges", 7),
        }


class SalesManager:
    def _init_(self):
        self.sales = [
            Sale(1, 5, 15.0),
            Sale(2, 2, 6.0),
            Sale(1, 3, 9.0),
            Sale(3, 4, 12.0),
        ]


# Running the reports
inventory_manager = InventoryManager()
sales_manager = SalesManager()

inventory_report(inventory_manager)
sales_report(sales_manager)


