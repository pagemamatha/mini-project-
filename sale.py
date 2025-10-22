from datetime import datetime

class Sale:
    def _init_(self, sale_id, product_id, quantity, unit_price):
        self.sale_id = sale_id
        self.product_id = product_id
        self.quantity = quantity
        self.unit_price = unit_price
        self.date = datetime.now()
        self.total_price = self.unit_price * self.quantity

    def display(self):
        print(f"Sale ID: {self.sale_id}, Product ID: {self.product_id}, "
              f"Quantity: {self.quantity}, Unit Price: ${self.unit_price:.2f}, "
              f"Total: ${self.total_price:.2f}, Date: {self.date.strftime('%Y-%m-%d %H:%M:%S')}")


# --- Test it ---
sale1 = Sale(1, 101, 3, 999.99)
sale1.display()

