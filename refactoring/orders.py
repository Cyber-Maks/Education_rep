class Order:

    def __init__(self, items):
        self.items = items
        self.discount = 0.1

    # Выделенный метод расчёта стоимости товаров
    def calculate_subtotal(self):
        total = 0

        for item in self.items:
            total += item["price"] * item["quantity"]

        return total

    def calculate_total(self):
        total = self.calculate_subtotal()
        discount = total * self.discount

        return round(total - discount, 2)

    def generate_report(self):
        total = self.calculate_subtotal()
        quantity = 0

        for item in self.items:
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

