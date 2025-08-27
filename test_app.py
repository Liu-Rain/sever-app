import unittest
import requests

# Suppose your route calls app.services.user_service.get_user()
class FlaskAppTestCase(unittest.TestCase):
    def test_empty_name(self):
        resp = requests.post(f"http://localhost:8080/api", json=[{"Name": "", "Age": 13}] )
        try:
            self.assertEqual(resp.status_code, 400)
            self.assertEqual(resp.json(), {"error": "Name is required"})
        except Exception as e:
            self.fail(f"Test failed due to unexpected error: {e}")

    def test_999_age(self):
        resp = requests.post(f"http://localhost:8080/api", json=[{"Name": "John", "Age": 999}])
        try:
            self.assertEqual(resp.status_code, 400)
            self.assertEqual(resp.json(), {"error": "Age should be between 0 and 100, not 999"})
        except Exception as e:
            self.fail(f"Test failed due to unexpected error: {e}")

if __name__ == "__main__":
    unittest.main()

