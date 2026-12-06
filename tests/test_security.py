
import unittest
import tempfile
from pathlib import Path

from utils.integrity import (
    calculate_file_hash,
    verify_file_integrity
)

from utils.file_validator import validate_file

from utils.security_analyzer import analyze_security


class TestCloudSecurity(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_folder = Path(self.temp_dir.name)

        self.original_file = self.test_folder / "original.txt"
        self.received_file = self.test_folder / "received.txt"

        self.original_file.write_text(
            "Cloud Security Simulation Test"
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_file_hash(self):

        file_hash = calculate_file_hash(self.original_file)

        self.assertEqual(len(file_hash), 64)

    def test_integrity_success(self):

        self.received_file.write_text(
            "Cloud Security Simulation Test"
        )

        result = verify_file_integrity(
            self.original_file,
            self.received_file
        )

        self.assertTrue(result["integrity_verified"])

    def test_integrity_failure(self):

        self.received_file.write_text(
            "Modified file content"
        )

        result = verify_file_integrity(
            self.original_file,
            self.received_file
        )

        self.assertFalse(result["integrity_verified"])

    def test_valid_file(self):

        valid, message = validate_file(self.original_file)

        self.assertTrue(valid)

    def test_invalid_file(self):

        invalid_file = self.test_folder / "program.exe"

        invalid_file.write_text("Test")

        valid, message = validate_file(invalid_file)

        self.assertFalse(valid)

    def test_secure_analysis(self):

        result = analyze_security(True, True, True)

        self.assertEqual(
            result["security_status"],
            "SECURE"
        )

    def test_warning_analysis(self):

        result = analyze_security(True, True, False)

        self.assertEqual(
            result["security_status"],
            "WARNING"
        )


if __name__ == "__main__":

    print("\nRunning Cloud Security Tests...\n")

    unittest.main(verbosity=2)
