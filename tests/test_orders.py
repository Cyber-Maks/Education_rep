import unittest
from refactoring.orders import Order, OrderService


class TestOrder(unittest.TestCase):

    def setUp(self):
        self.order = Order([
            {"price": 100, "quantity": 2},
            {"price": 300, "quantity": 1}
        ])

    # Проверка итоговой стоимости
    def test_calculate_total(self):
        self.assertEqual(self.order.calculate_total(), 450)

    # Проверка пустого заказа
    def test_empty_order(self):
        self.assertEqual(Order([]).calculate_total(), 0)

    # Проверка формирования отчёта
    def test_generate_report(self):
        self.assertEqual(self.order.generate_report(), {
            "quantity": 3,
            "subtotal": 500,
            "discount": 50,
            "total": 450
        })

    # Проверка сервиса заказов
    def test_order_service(self):
        service = OrderService(self.order)
        self.assertEqual(service.calculate_total(), 450)

    # Проверка размера скидки
    def test_discount(self):
        self.assertEqual(self.order.discount, 0.1)


if __name__ == "__main__":
    unittest.main()
