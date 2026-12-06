
import unittest

from utils.security_analyzer import analyze_security


class TestSecurityAnalyzer(unittest.TestCase):

    def test_all_security_checks_pass(self):

        result = analyze_security(True, True, True)

        self.assertEqual(result["security_status"], "SECURE")
        self.assertEqual(result["issues"], [])

    def test_encryption_failure(self):

        result = analyze_security(False, True, True)

        self.assertEqual(result["security_status"], "WARNING")
        self.assertIn(
            "Encryption failed.",
            result["issues"]
        )

    def test_decryption_failure(self):

        result = analyze_security(True, False, True)

        self.assertEqual(result["security_status"], "WARNING")
        self.assertIn(
            "Decryption failed.",
            result["issues"]
        )

    def test_integrity_failure(self):

        result = analyze_security(True, True, False)

        self.assertEqual(result["security_status"], "WARNING")
        self.assertIn(
            "File integrity verification failed.",
            result["issues"]
        )

    def test_multiple_failures(self):

        result = analyze_security(False, False, False)

        self.assertEqual(result["security_status"], "WARNING")
        self.assertEqual(len(result["issues"]), 3)
        self.assertEqual(len(result["recommendations"]), 3)


if __name__ == "__main__":

    print("\nRunning Security Analyzer Tests...\n")

    unittest.main(verbosity=2)
