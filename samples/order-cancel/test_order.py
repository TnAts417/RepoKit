import unittest

from order import Order


class CancelOrderTest(unittest.TestCase):
    def test_pending_order_changes_to_cancelled(self):
        order = Order("pending_payment")
        self.assertIs(order.cancel(), True)
        self.assertEqual(order.status, "cancelled")

    def test_paid_order_is_rejected_and_preserved(self):
        order = Order("paid")
        self.assertIs(order.cancel(), False)
        self.assertEqual(order.status, "paid")

    def test_retry_returns_success_without_changing_status(self):
        order = Order("pending_payment")
        self.assertIs(order.cancel(), True)
        self.assertEqual(order.status, "cancelled")
        self.assertIs(order.cancel(), True)
        self.assertEqual(order.status, "cancelled")
