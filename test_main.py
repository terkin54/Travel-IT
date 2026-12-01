import unittest
from main import make_route


class RouteTest(unittest.TestCase):
    def test_valid_route(self):
        self.assertEqual(make_route("Москва", "2027-01-15"), {"city": "Москва", "date": "2027-01-15"})

    def test_empty_city(self):
        with self.assertRaises(ValueError):
            make_route("", "2027-01-15")

    def test_empty_date(self):
        with self.assertRaises(ValueError):
            make_route("Москва", "")


if __name__ == "__main__":
    unittest.main()
