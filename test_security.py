
import unittest
import re
from app import app


class SecurityTests(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_vulnerable_page(self):
        response = self.client.get("/vulnerable")
        self.assertEqual(response.status_code, 200)

    def test_secure_page(self):
        response = self.client.get("/secure")
        self.assertEqual(response.status_code, 200)

    def test_vulnerable_no_csp(self):
        response = self.client.get("/vulnerable")
        self.assertNotIn(
            "Content-Security-Policy", response.headers
        )

    def test_secure_has_csp(self):
        response = self.client.get("/secure")
        self.assertIn(
            "Content-Security-Policy", response.headers
        )

    def test_matching_nonce(self):
        response = self.client.get("/secure")
        policy = response.headers["Content-Security-Policy"]
        html = response.get_data(as_text=True)

        nonce = re.search(r"'nonce-([^']+)'", policy).group(1)

        self.assertIn(
            f'<script nonce="{nonce}" src="/static/checkout.js">',
            html
        )

    def test_unique_nonce(self):
        first = self.client.get("/secure")
        second = self.client.get("/secure")

        self.assertNotEqual(
            first.headers["Content-Security-Policy"],
            second.headers["Content-Security-Policy"]
        )

    def test_unauthorized_script(self):
        response = self.client.get("/secure")
        html = response.get_data(as_text=True)

        self.assertIn(
            '<script src="/static/skimmer-demo.js">',
            html
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
