
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

from simulation import data_at_rest


class TestDataAtRest(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_folder = Path(self.temp_dir.name)

        self.storage_file = self.test_folder / "stored_data.encrypted"
        self.key_file = self.test_folder / "storage.key"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_data_encryption_and_storage(self):

        original_data = b"Cloud Security Simulation"

        with patch.object(
            data_at_rest,
            "STORAGE_FILE",
            self.storage_file
        ), patch.object(
            data_at_rest,
            "KEY_FILE",
            self.key_file
        ):

            original_hash, encryption_time = (
                data_at_rest.store_secure_data(original_data)
            )

        self.assertTrue(self.storage_file.exists())
        self.assertTrue(self.key_file.exists())
        self.assertGreaterEqual(encryption_time, 0)

    def test_stored_data_can_be_decrypted(self):

        original_data = b"Cloud Security Simulation"

        with patch.object(
            data_at_rest,
            "STORAGE_FILE",
            self.storage_file
        ), patch.object(
            data_at_rest,
            "KEY_FILE",
            self.key_file
        ):

            original_hash, _ = (
                data_at_rest.store_secure_data(original_data)
            )

            decrypted_data, _, integrity_verified = (
                data_at_rest.retrieve_secure_data(original_hash)
            )

        self.assertEqual(decrypted_data, original_data)
        self.assertTrue(integrity_verified)

    def test_encrypted_data_is_not_plain_text(self):

        original_data = b"Cloud Security Simulation"

        with patch.object(
            data_at_rest,
            "STORAGE_FILE",
            self.storage_file
        ), patch.object(
            data_at_rest,
            "KEY_FILE",
            self.key_file
        ):

            data_at_rest.store_secure_data(original_data)

        encrypted_data = self.storage_file.read_bytes()

        self.assertNotEqual(encrypted_data, original_data)


if __name__ == "__main__":

    print("\nRunning Data-at-Rest Tests...\n")

    unittest.main(verbosity=2)
