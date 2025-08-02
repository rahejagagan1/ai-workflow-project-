import unittest
from app import app

class APITestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_health_check(self):
        res = self.app.get("/health")
        self.assertEqual(res.status_code, 200)

    def test_predict(self):
        res = self.app.get("/predict?country=USA")
        self.assertEqual(res.status_code, 200)
