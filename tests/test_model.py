import unittest
import model

class ModelTestCase(unittest.TestCase):
    def test_predict_for_country(self):
        res = model.predict_for_country("USA")
        self.assertIn("prediction", res)
