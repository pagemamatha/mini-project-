from inventory_manager import InventoryManager
from sales_manager import SalesManager
from product import Product
from reports import inventory_report, sales_report
from exceptions import OutOfStockError

def main():
    inventory = InventoryManager()
    sales = SalesManager(inventory)

    while True:
        print("\n--- Inventory & Sales System ---")
        print("1. Add Product")
        print("2. List Products")
        print("3. Record Sale")
        print("4. Inventory Report")
        print("5. Sales Report")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == '1':
            pid = input("Product ID: ").strip()
            if inventory.get_product(pid):  # Assuming this method exists
                print("Error: Product ID already exists.")
                continue

            name = input("Name: ").strip()

            try:
                price = float(input("Price: "))
                stock = int(input("Stock: "))
            except ValueError:
                print("Error: Price must be a number and stock must be an integer.")
                continue

            p = Product(pid, name, price, stock)
            inventory.add_product(p)
            print("Product added successfully.")

        elif choice == '2':
            inventory.list_products()

        elif choice == '3':
            pid = input("Product ID to sell: ").strip()
            try:
                qty = int(input("Quantity: "))
            except ValueError:
                print("Error: Quantity must be an integer.")
                continue

            try:
                sales.record_sale(pid, qty)
                print("Sale recorded successfully.")
            except OutOfStockError as e:
                print(f"Error: {e}")
            except KeyError:
                print("Error: Product not found.")

        elif choice == '4':
            inventory_report(inventory)

        elif choice == '5':
            sales_report(sales)

        elif choice == '6':
            print("Exiting...")
            break

        else:
            print("Invalid option. Please choose a valid number.")

if _name_ == "_main_":
    try:
        main()
    

