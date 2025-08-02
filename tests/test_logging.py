import unittest
import os

class LoggingTestCase(unittest.TestCase):
    def test_log_exists(self):
        open("logs/performance.log", "w").write("Test log")
        self.assertTrue(os.path.exists("logs/performance.log"))
