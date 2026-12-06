
import unittest

from pathlib import Path

from encryption.file_encryption import encrypt_file
from decryption.file_decryption import decrypt_file


class TestEncryptionWorkflow(unittest.TestCase):

    def setUp(self):

        self.base_dir = Path(__file__).resolve().parent.parent

        self.test_file = self.base_dir / "workflow_original.txt"

        self.original_content = (
            b"Cloud Security Simulation Encryption Workflow Test"
        )

        self.test_file.write_bytes(self.original_content)

    def tearDown(self):

        encrypted_file = self.base_dir / "encrypted_files" / (
            self.test_file.name + ".encrypted"
        )

        key_file = self.base_dir / "keys" / (
            self.test_file.name + ".key"
        )

        decrypted_file = self.base_dir / "decrypted_files" / (
            self.test_file.name
        )

        for file_path in [
            self.test_file,
            encrypted_file,
            key_file,
            decrypted_file
        ]:

            if file_path.exists():
                file_path.unlink()

    def test_complete_encryption_decryption_workflow(self):

        # Step 1: Encrypt the original file
        encrypted_file, key_file = encrypt_file(self.test_file)

        self.assertTrue(Path(encrypted_file).exists())
        self.assertTrue(Path(key_file).exists())

        # Step 2: Decrypt the encrypted file
        decrypted_file, decrypted_hash = decrypt_file(
            encrypted_file,
            key_file
        )

        self.assertTrue(Path(decrypted_file).exists())

        # Step 3: Verify original and decrypted content
        decrypted_content = Path(decrypted_file).read_bytes()

        self.assertEqual(
            decrypted_content,
            self.original_content
        )

        self.assertEqual(
            len(decrypted_hash),
            64
        )


if __name__ == "__main__":

    unittest.main(verbosity=2)
