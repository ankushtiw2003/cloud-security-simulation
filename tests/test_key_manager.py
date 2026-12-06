
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

from cryptography.fernet import Fernet
from utils import key_manager


class TestKeyManager(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_folder = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_generate_key(self):

        with patch.object(key_manager, "KEY_FOLDER", self.test_folder):
            key_path = key_manager.generate_key("test.key")

        self.assertTrue(key_path.exists())

        key = key_path.read_bytes()

        # Check that the generated key is valid
        Fernet(key)

    def test_load_key(self):

        key = Fernet.generate_key()
        key_path = self.test_folder / "test.key"
        key_path.write_bytes(key)

        with patch.object(key_manager, "KEY_FOLDER", self.test_folder):
            loaded_key = key_manager.load_key("test.key")

        self.assertEqual(loaded_key, key)

    def test_missing_key(self):

        with patch.object(key_manager, "KEY_FOLDER", self.test_folder):
            with self.assertRaises(FileNotFoundError):
                key_manager.load_key("missing.key")

    def test_generated_key_can_encrypt_and_decrypt(self):

        with patch.object(key_manager, "KEY_FOLDER", self.test_folder):
            key_manager.generate_key("encryption_test.key")
            loaded_key = key_manager.load_key("encryption_test.key")

        cipher = Fernet(loaded_key)

        original_data = b"Cloud Security Simulation"

        encrypted_data = cipher.encrypt(original_data)
        decrypted_data = cipher.decrypt(encrypted_data)

        self.assertEqual(decrypted_data, original_data)


if __name__ == "__main__":

    print("\nRunning Key Manager Tests...\n")

    unittest.main(verbosity=2)
