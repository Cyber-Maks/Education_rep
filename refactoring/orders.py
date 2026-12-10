class Order:

    def __init__(self, items):
        self.items = items
        self._discount = 0.1

    # Получение размера скидки
    @property
    def discount(self):
        return self._discount

    # Установка размера скидки
    @discount.setter
    def discount(self, value):
        self._discount = value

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
        return OrderReport(self).generate()


# Отдельный класс для формирования отчёта
class OrderReport:

    def __init__(self, order):
        self.order = order

    def generate(self):
        total = self.order.calculate_subtotal()
        quantity = 0

        for item in self.order.items:
            quantity += item["quantity"]

        discount = total * self.order.discount

        return {
            "quantity": quantity,
            "subtotal": total,
            "discount": round(discount, 2),
            "total": round(total - discount, 2)
        }


