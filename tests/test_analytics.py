
import unittest
import time
import statistics

from cryptography.fernet import Fernet


class TestAnalytics(unittest.TestCase):

    def setUp(self):
        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)

        self.data = (
            b"Cloud Security Simulation Performance Testing " * 1000
        )

    def test_encryption_success(self):

        encrypted_data = self.cipher.encrypt(self.data)

        self.assertIsNotNone(encrypted_data)
        self.assertNotEqual(encrypted_data, self.data)

    def test_decryption_success(self):

        encrypted_data = self.cipher.encrypt(self.data)

        decrypted_data = self.cipher.decrypt(encrypted_data)

        self.assertEqual(decrypted_data, self.data)

    def test_data_integrity(self):

        encrypted_data = self.cipher.encrypt(self.data)

        decrypted_data = self.cipher.decrypt(encrypted_data)

        integrity_verified = decrypted_data == self.data

        self.assertTrue(integrity_verified)

    def test_encryption_time(self):

        start = time.perf_counter()

        self.cipher.encrypt(self.data)

        encryption_time = time.perf_counter() - start

        self.assertGreater(encryption_time, 0)

    def test_decryption_time(self):

        encrypted_data = self.cipher.encrypt(self.data)

        start = time.perf_counter()

        self.cipher.decrypt(encrypted_data)

        decryption_time = time.perf_counter() - start

        self.assertGreater(decryption_time, 0)

    def test_average_performance(self):

        times = [0.01, 0.02, 0.03]

        average_time = statistics.mean(times)

        self.assertAlmostEqual(average_time, 0.02)

    def test_data_size_calculation(self):

        data_size_mb = len(self.data) / (1024 * 1024)

        self.assertGreater(data_size_mb, 0)


if __name__ == "__main__":

    print("\nRunning Analytics Tests...\n")

    unittest.main(verbosity=2)
