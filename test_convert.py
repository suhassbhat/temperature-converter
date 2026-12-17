import unittest
from convert import celsius_to_fahrenheit, fahrenheit_to_celsius


class TestConvert(unittest.TestCase):

    def test_boiling_c_to_f(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(100), 212.0)

    def test_freezing_c_to_f(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(0), 32.0)

    def test_negative_c_to_f(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(-40), -40.0)

    def test_body_temp_f_to_c(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(98.6), 37.0, places=1)

    def test_freezing_f_to_c(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(32), 0.0)

    def test_negative_f_to_c(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(-40), -40.0)


if __name__ == "__main__":
    unittest.main()
