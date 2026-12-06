
import unittest
from unittest.mock import patch
from io import StringIO

from utils.performance_monitor import monitor_performance


class TestPerformanceMonitor(unittest.TestCase):

    def test_function_result(self):

        @monitor_performance
        def sample_function():
            return 100

        with patch("builtins.print"):
            result = sample_function()

        self.assertEqual(result, 100)

    def test_function_execution(self):

        @monitor_performance
        def sample_function():
            return "Task completed"

        with patch("builtins.print"):
            result = sample_function()

        self.assertEqual(result, "Task completed")

    def test_performance_report(self):

        @monitor_performance
        def sample_function():
            return True

        output = StringIO()

        from contextlib import redirect_stdout

        with redirect_stdout(output):
            result = sample_function()

        report = output.getvalue()

        self.assertTrue(result)
        self.assertIn("PERFORMANCE REPORT", report)
        self.assertIn("Execution Time", report)
        self.assertIn("Memory Before", report)
        self.assertIn("Memory After", report)


if __name__ == "__main__":

    print("\nRunning Performance Monitor Tests...\n")

    unittest.main(verbosity=2)
