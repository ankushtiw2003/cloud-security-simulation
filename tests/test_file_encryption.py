
import unittest
import tempfile

from pathlib import Path
from unittest.mock import patch

from cryptography.fernet import Fernet

from encryption import file_encryption


class TestFileEncryption(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_folder = Path(self.temp_dir.name)

        self.original_file = self.test_folder / "test.txt"
        self.encrypted_folder = self.test_folder / "encrypted"
        self.key_folder = self.test_folder / "keys"

        self.encrypted_folder.mkdir()
        self.key_folder.mkdir()

        self.original_data = b"Cloud Security Simulation Test Data"

        self.original_file.write_bytes(self.original_data)

    def tearDown(self):

        self.temp_dir.cleanup()

    def test_key_generation(self):

        key = file_encryption.generate_key()

        self.assertIsInstance(key, bytes)

        # Confirm that the key is valid for Fernet.
        Fernet(key)

    def test_file_encryption(self):

        with patch.object(
            file_encryption,
            "ENCRYPTED_FOLDER",
            self.encrypted_folder
        ), patch.object(
            file_encryption,
            "KEY_FOLDER",
            self.key_folder
        ):

            encrypted_path, key_path = (
                file_encryption.encrypt_file(self.original_file)
            )

        self.assertTrue(encrypted_path.exists())
        self.assertTrue(key_path.exists())

    def test_encrypted_file_can_be_decrypted(self):

        with patch.object(
            file_encryption,
            "ENCRYPTED_FOLDER",
            self.encrypted_folder
        ), patch.object(
            file_encryption,
            "KEY_FOLDER",
            self.key_folder
        ):

            encrypted_path, key_path = (
                file_encryption.encrypt_file(self.original_file)
            )

        key = key_path.read_bytes()
        encrypted_data = encrypted_path.read_bytes()

        cipher = Fernet(key)

        decrypted_data = cipher.decrypt(encrypted_data)

        self.assertEqual(decrypted_data, self.original_data)

    def test_encrypted_data_is_not_plain_text(self):

        with patch.object(
            file_encryption,
            "ENCRYPTED_FOLDER",
            self.encrypted_folder
        ), patch.object(
            file_encryption,
            "KEY_FOLDER",
            self.key_folder
        ):

            encrypted_path, _ = (
                file_encryption.encrypt_file(self.original_file)
            )

        encrypted_data = encrypted_path.read_bytes()

        self.assertNotEqual(
            encrypted_data,
            self.original_data
        )

    def test_missing_file(self):

        missing_file = self.test_folder / "missing.txt"

        with self.assertRaises(FileNotFoundError):

            file_encryption.encrypt_file(missing_file)


if __name__ == "__main__":

    print("\nRunning File Encryption Tests...\n")

    unittest.main(verbosity=2)
