class Order:

    def __init__(self, items):
        self.items = items
        self.discount = 0.1

    def calculate_total(self):
        total = 0

        for item in self.items:
            total += item["price"] * item["quantity"]

        discount = total * self.discount
        total -= discount

        return round(total, 2)

    def generate_report(self):
        total = 0
        quantity = 0

        for item in self.items:
            total += item["price"] * item["quantity"]
            quantity += item["quantity"]

        discount = total * self.discount

        return {
            "quantity": quantity,
            "subtotal": total,
            "discount": round(discount, 2),
            "total": round(total - discount, 2)
        }


class OrderService:

    def __init__(self, order):
        self.order = order

    def calculate_total(self):
        return self.order.calculate_total()
