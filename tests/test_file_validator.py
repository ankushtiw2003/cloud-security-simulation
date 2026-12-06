
import unittest
import tempfile
from pathlib import Path

from utils.file_validator import validate_file, MAX_FILE_SIZE


class TestFileValidator(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_folder = Path(self.temp_dir.name)

    def tearDown(self):

        self.temp_dir.cleanup()

    def test_valid_text_file(self):

        file_path = self.test_folder / "sample.txt"
        file_path.write_text("Cloud security test")

        valid, message = validate_file(file_path)

        self.assertTrue(valid)
        self.assertEqual(
            message,
            "File validation successful!"
        )

    def test_invalid_extension(self):

        file_path = self.test_folder / "sample.exe"
        file_path.write_text("Invalid file")

        valid, message = validate_file(file_path)

        self.assertFalse(valid)
        self.assertEqual(
            message,
            "File type is not allowed."
        )

    def test_missing_file(self):

        file_path = self.test_folder / "missing.txt"

        valid, message = validate_file(file_path)

        self.assertFalse(valid)
        self.assertEqual(
            message,
            "File does not exist."
        )

    def test_oversized_file(self):

        file_path = self.test_folder / "large.txt"

        with open(file_path, "wb") as file:
            file.write(b"A" * (MAX_FILE_SIZE + 1))

        valid, message = validate_file(file_path)

        self.assertFalse(valid)
        self.assertEqual(
            message,
            "File size exceeds the 16 MB limit."
        )


if __name__ == "__main__":

    print("\nRunning File Validator Tests...\n")

    unittest.main(verbosity=2)
