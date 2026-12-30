
import unittest
from unittest.mock import patch, Mock

import requests

from src.checker import check_api


class TestChecker(unittest.TestCase):

    def test_successful_api(self):

        response = Mock()
        response.status_code = 200

        with patch("src.checker.requests.get", return_value=response):
            result = check_api("Google", "https://google.com")

        self.assertTrue(result.success)

    def test_http_error(self):

        error_response = Mock()
        error_response.status_code = 404

        error = requests.exceptions.HTTPError("Not Found")
        error.response = error_response

        response = Mock()
        response.status_code = 404
        response.raise_for_status.side_effect = error

        with patch("src.checker.requests.get", return_value=response):
            result = check_api("Test", "https://example.com")

        self.assertFalse(result.success)
        self.assertEqual(result.status_code, 404)

    def test_timeout(self):

        with patch(
            "src.checker.requests.get",
            side_effect=requests.exceptions.Timeout
        ):
            result = check_api("Test", "https://example.com")

        self.assertFalse(result.success)
        self.assertEqual(result.error, "Request timed out")

    def test_connection_error(self):

        with patch(
            "src.checker.requests.get",
            side_effect=requests.exceptions.ConnectionError
        ):
            result = check_api("Test", "https://example.com")

        self.assertFalse(result.success)
        self.assertEqual(result.error, "Connection failed")


if __name__ == "__main__":
    unittest.main()


class Product:
    def __init__(product_name,price):
        self.product_name = product_name
        self.price = price
product = Product("Laptop",50000)