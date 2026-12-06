
import unittest
import tempfile

from pathlib import Path
from unittest.mock import patch

from cryptography.fernet import Fernet

from decryption import file_decryption


class TestFileDecryption(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_folder = Path(self.temp_dir.name)

        self.encrypted_file = self.test_folder / "test.txt.encrypted"
        self.key_file = self.test_folder / "test.txt.key"

        self.decrypted_folder = self.test_folder / "decrypted"
        self.decrypted_folder.mkdir()

        self.original_data = b"Cloud Security Simulation Test Data"

        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)

        encrypted_data = self.cipher.encrypt(self.original_data)

        self.encrypted_file.write_bytes(encrypted_data)
        self.key_file.write_bytes(self.key)

    def tearDown(self):

        self.temp_dir.cleanup()

    def test_successful_decryption(self):

        with patch.object(
            file_decryption,
            "DECRYPTED_FOLDER",
            self.decrypted_folder
        ):

            output_path, decrypted_hash = (
                file_decryption.decrypt_file(
                    self.encrypted_file,
                    self.key_file
                )
            )

        self.assertTrue(output_path.exists())
        self.assertEqual(output_path.read_bytes(), self.original_data)
        self.assertEqual(len(decrypted_hash), 64)

    def test_decrypted_file_integrity(self):

        with patch.object(
            file_decryption,
            "DECRYPTED_FOLDER",
            self.decrypted_folder
        ):

            output_path, decrypted_hash = (
                file_decryption.decrypt_file(
                    self.encrypted_file,
                    self.key_file
                )
            )

        self.assertEqual(
            decrypted_hash,
            file_decryption.calculate_hash(
                output_path.read_bytes()
            )
        )

    def test_missing_encrypted_file(self):

        missing_file = self.test_folder / "missing.encrypted"

        with self.assertRaises(FileNotFoundError):

            file_decryption.decrypt_file(
                missing_file,
                self.key_file
            )

    def test_missing_key_file(self):

        missing_key = self.test_folder / "missing.key"

        with self.assertRaises(FileNotFoundError):

            file_decryption.decrypt_file(
                self.encrypted_file,
                missing_key
            )

    def test_invalid_encryption_key(self):

        wrong_key = Fernet.generate_key()
        self.key_file.write_bytes(wrong_key)

        with patch.object(
            file_decryption,
            "DECRYPTED_FOLDER",
            self.decrypted_folder
        ):

            with self.assertRaises(ValueError):

                file_decryption.decrypt_file(
                    self.encrypted_file,
                    self.key_file
                )

    def test_hash_calculation(self):

        file_hash = file_decryption.calculate_hash(
            self.original_data
        )

        self.assertEqual(len(file_hash), 64)
        self.assertIsInstance(file_hash, str)


if __name__ == "__main__":

    print("\nRunning File Decryption Tests...\n")

    unittest.main(verbosity=2)
