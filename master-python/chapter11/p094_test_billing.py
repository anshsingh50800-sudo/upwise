import unittest
from billing import add_gst

class TestAddGst(unittest.TestCase):
    def test_default_rate(self):
        self.assertEqual(add_gst(100), 118.0)

    def test_custom_rate(self):
        self.assertAlmostEqual(add_gst(50, 0.05), 52.5)

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            add_gst(-1)

if __name__ == "__main__":
    unittest.main()
