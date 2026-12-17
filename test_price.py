import unittest
from price import price_with_tax


class TestPrice(unittest.TestCase):
    def test_tax(self):
        self.assertEqual(price_with_tax(1000), 1100)

    def test_zero(self):
        self.assertEqual(price_with_tax(0), 0)


if __name__ == "__main__":
    unittest.main()
