
import unittest

from app import app


class TestFlaskApplication(unittest.TestCase):

    def setUp(self):

        app.config["TESTING"] = True

        self.client = app.test_client()

    def test_homepage(self):

        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

    def test_dashboard_page(self):

        response = self.client.get("/dashboard")

        self.assertEqual(response.status_code, 200)

    def test_results_page(self):

        response = self.client.get("/results")

        self.assertEqual(response.status_code, 200)

    def test_application_configuration(self):

        self.assertIsNotNone(app)

        self.assertTrue(app.config["TESTING"])


if __name__ == "__main__":

    print("\nRunning Flask Application Tests...\n")

    unittest.main(verbosity=2)
