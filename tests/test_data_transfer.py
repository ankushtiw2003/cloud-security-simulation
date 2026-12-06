
import unittest

from simulation.data_transfer import sender, receiver


class TestDataTransfer(unittest.TestCase):

    def setUp(self):
        self.original_data = (
            b"Cloud Security Simulation Data Transfer Test"
        )

    def test_sender_encryption(self):

        encrypted_data, original_hash, encryption_time = sender(
            self.original_data
        )

        self.assertIsInstance(encrypted_data, bytes)
        self.assertNotEqual(encrypted_data, self.original_data)
        self.assertEqual(len(original_hash), 64)
        self.assertGreaterEqual(encryption_time, 0)

    def test_receiver_decryption(self):

        encrypted_data, original_hash, encryption_time = sender(
            self.original_data
        )

        decrypted_data, integrity_verified, decryption_time = receiver(
            encrypted_data,
            original_hash
        )

        self.assertEqual(decrypted_data, self.original_data)
        self.assertTrue(integrity_verified)
        self.assertGreaterEqual(decryption_time, 0)

    def test_data_transfer_integrity(self):

        encrypted_data, original_hash, _ = sender(
            self.original_data
        )

        decrypted_data, integrity_verified, _ = receiver(
            encrypted_data,
            original_hash
        )

        self.assertTrue(integrity_verified)
        self.assertEqual(decrypted_data, self.original_data)


if __name__ == "__main__":

    print("\nRunning Data Transfer Tests...\n")

    unittest.main(verbosity=2)
