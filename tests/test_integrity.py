
import unittest
import tempfile
from pathlib import Path

from utils.integrity import (
    calculate_file_hash,
    verify_file_integrity
)


class TestIntegrity(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_folder = Path(self.temp_dir.name)

        self.original_file = self.test_folder / "original.txt"
        self.received_file = self.test_folder / "received.txt"

    def tearDown(self):

        self.temp_dir.cleanup()

    def test_calculate_file_hash(self):

        self.original_file.write_text(
            "Cloud Security Simulation"
        )

        file_hash = calculate_file_hash(self.original_file)

        self.assertEqual(len(file_hash), 64)
        self.assertIsInstance(file_hash, str)

    def test_identical_files(self):

        self.original_file.write_text("Secure Cloud Data")
        self.received_file.write_text("Secure Cloud Data")

        result = verify_file_integrity(
            self.original_file,
            self.received_file
        )

        self.assertTrue(result["integrity_verified"])

        self.assertEqual(
            result["original_hash"],
            result["received_hash"]
        )

    def test_different_files(self):

        self.original_file.write_text("Original Data")
        self.received_file.write_text("Modified Data")

        result = verify_file_integrity(
            self.original_file,
            self.received_file
        )

        self.assertFalse(result["integrity_verified"])

        self.assertNotEqual(
            result["original_hash"],
            result["received_hash"]
        )

    def test_missing_file(self):

        with self.assertRaises(FileNotFoundError):

            calculate_file_hash(
                self.test_folder / "missing.txt"
            )

    def test_empty_file_hash(self):

        self.original_file.write_bytes(b"")

        file_hash = calculate_file_hash(self.original_file)

        self.assertEqual(len(file_hash), 64)


if __name__ == "__main__":

    print("\nRunning Integrity Tests...\n")

    unittest.main(verbosity=2)
