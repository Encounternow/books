import sys
import unittest

# ── 被測試的程式 ──
def delivery_fee(total):
    """滿 200 元免外送費，否則 15 元"""
    return 0 if total >= 200 else 15

def place_order(student, price, wallet, notifier):
    if not wallet.charge(student, price):
        return False
    notifier.send(student, "訂購成功")
    return True

# ── 測試替身：用假的東西取代真的錢包和真的通知 ──
class FakeWallet:                      # 假物件：有簡化但能運作的行為
    def __init__(self, balance): self.balance = balance
    def charge(self, student, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        return True

class SpyNotifier:                     # 間諜：記下自己被怎麼呼叫
    def __init__(self): self.sent = []
    def send(self, who, text): self.sent.append((who, text))

# ── 測試 ──
class DeliveryFeeTest(unittest.TestCase):
    def test_boundaries(self):
        """外送費：邊界的兩側都要測"""
        for total, expected in [(0, 15), (199, 15), (200, 0), (201, 0)]:
            with self.subTest(total=total):
                self.assertEqual(delivery_fee(total), expected)

class PlaceOrderTest(unittest.TestCase):
    def test_success(self):
        """餘額足夠：扣款，並且通知一次"""
        wallet, notifier = FakeWallet(100), SpyNotifier()
        self.assertTrue(place_order("小華", 90, wallet, notifier))
        self.assertEqual(wallet.balance, 10)
        self.assertEqual(notifier.sent, [("小華", "訂購成功")])

    def test_insufficient_balance(self):
        """餘額不足：不扣款，也不通知"""
        wallet, notifier = FakeWallet(50), SpyNotifier()
        self.assertFalse(place_order("小美", 90, wallet, notifier))
        self.assertEqual(wallet.balance, 50)
        self.assertEqual(notifier.sent, [])

suite = unittest.TestSuite()
for case in (DeliveryFeeTest, PlaceOrderTest):
    suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(case))
result = unittest.TextTestRunner(stream=sys.stdout, verbosity=2).run(suite)
print("跑了", result.testsRun, "個測試，失敗", len(result.failures) + len(result.errors), "個")
