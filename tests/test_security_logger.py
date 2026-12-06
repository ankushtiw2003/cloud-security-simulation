
import unittest
import tempfile
import logging

from pathlib import Path
from unittest.mock import patch

from utils import security_logger


class TestSecurityLogger(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.test_log_file = (
            Path(self.temp_dir.name) / "security.log"
        )

        self.handler = logging.FileHandler(
            self.test_log_file,
            mode="w"
        )

        self.handler.setFormatter(
            logging.Formatter("%(levelname)s - %(message)s")
        )

        security_logger.security_logger.addHandler(
            self.handler
        )

    def tearDown(self):

        security_logger.security_logger.removeHandler(
            self.handler
        )

        self.handler.close()

        self.temp_dir.cleanup()

    def read_log(self):

        self.handler.flush()

        return self.test_log_file.read_text()

    def test_encryption_logging(self):

        security_logger.log_encryption("Encryption successful")

        self.assertIn(
            "INFO - ENCRYPTION: Encryption successful",
            self.read_log()
        )

    def test_decryption_logging(self):

        security_logger.log_decryption("Decryption successful")

        self.assertIn(
            "INFO - DECRYPTION: Decryption successful",
            self.read_log()
        )

    def test_integrity_logging(self):

        security_logger.log_integrity("Integrity verified")

        self.assertIn(
            "INFO - INTEGRITY: Integrity verified",
            self.read_log()
        )

    def test_error_logging(self):

        security_logger.log_error("Test error")

        self.assertIn(
            "ERROR - ERROR: Test error",
            self.read_log()
        )

    def test_security_event_logging(self):

        security_logger.log_security_event("Login detected")

        self.assertIn(
            "INFO - SECURITY EVENT: Login detected",
            self.read_log()
        )


if __name__ == "__main__":

    print("\nRunning Security Logger Tests...\n")

    unittest.main(verbosity=2)
