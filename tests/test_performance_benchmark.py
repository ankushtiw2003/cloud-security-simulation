
import unittest
import time
import tracemalloc
import os

import psutil

from cryptography.fernet import Fernet


class TestPerformanceBenchmark(unittest.TestCase):

    def setUp(self):

        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)

        self.data = (
            b"This is a sample cloud security simulation project. "
            * 1000
        )

        self.process = psutil.Process(os.getpid())

    def test_encryption_performance(self):

        start_time = time.perf_counter()

        encrypted_data = self.cipher.encrypt(self.data)

        encryption_time = time.perf_counter() - start_time

        self.assertIsNotNone(encrypted_data)
        self.assertGreater(encryption_time, 0)

    def test_decryption_performance(self):

        encrypted_data = self.cipher.encrypt(self.data)

        start_time = time.perf_counter()

        decrypted_data = self.cipher.decrypt(encrypted_data)

        decryption_time = time.perf_counter() - start_time

        self.assertEqual(decrypted_data, self.data)
        self.assertGreater(decryption_time, 0)

    def test_encrypted_data_size(self):

        encrypted_data = self.cipher.encrypt(self.data)

        self.assertGreater(len(encrypted_data), len(self.data))

    def test_cpu_measurement(self):

        cpu_usage = self.process.cpu_percent(interval=0.1)

        self.assertGreaterEqual(cpu_usage, 0)

    def test_memory_measurement(self):

        tracemalloc.start()

        encrypted_data = self.cipher.encrypt(self.data)

        current_memory, peak_memory = (
            tracemalloc.get_traced_memory()
        )

        tracemalloc.stop()

        self.assertGreater(current_memory, 0)
        self.assertGreaterEqual(peak_memory, current_memory)

    def test_data_integrity(self):

        encrypted_data = self.cipher.encrypt(self.data)

        decrypted_data = self.cipher.decrypt(encrypted_data)

        integrity_verified = decrypted_data == self.data

        self.assertTrue(integrity_verified)

    def test_original_data_size(self):

        self.assertGreater(len(self.data), 0)


if __name__ == "__main__":

    print("\nRunning Performance Benchmark Tests...\n")

    unittest.main(verbosity=2)
