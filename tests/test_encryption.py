
import unittest
import tempfile
from pathlib import Path

from cryptography.fernet import Fernet


class TestFileEncryption(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_folder = Path(self.temp_dir.name)

        # Generate a temporary encryption key
        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)

        # Create a sample file
        self.original_file = self.test_folder / "original.txt"
        self.encrypted_file = self.test_folder / "encrypted.bin"
        self.decrypted_file = self.test_folder / "decrypted.txt"

        self.original_content = b"Cloud Security Simulation Test"

        self.original_file.write_bytes(self.original_content)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_encryption(self):

        encrypted_data = self.cipher.encrypt(
            self.original_file.read_bytes()
        )

        self.encrypted_file.write_bytes(encrypted_data)

        self.assertNotEqual(
            encrypted_data,
            self.original_content
        )

        self.assertTrue(self.encrypted_file.exists())

    def test_decryption(self):

        encrypted_data = self.cipher.encrypt(
            self.original_file.read_bytes()
        )

        decrypted_data = self.cipher.decrypt(encrypted_data)

        self.decrypted_file.write_bytes(decrypted_data)

        self.assertEqual(
            decrypted_data,
            self.original_content
        )

    def test_encryption_and_decryption(self):

        original_data = self.original_file.read_bytes()

        encrypted_data = self.cipher.encrypt(original_data)

        decrypted_data = self.cipher.decrypt(encrypted_data)

        self.assertEqual(original_data, decrypted_data)

    def test_wrong_key(self):

        encrypted_data = self.cipher.encrypt(
            self.original_content
        )

        wrong_key = Fernet.generate_key()
        wrong_cipher = Fernet(wrong_key)

        with self.assertRaises(Exception):
            wrong_cipher.decrypt(encrypted_data)


if __name__ == "__main__":

    print("\nRunning Encryption and Decryption Tests...\n")

    unittest.main(verbosity=2)
