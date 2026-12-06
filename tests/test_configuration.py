
import unittest
from pathlib import Path

import config


class TestConfiguration(unittest.TestCase):

    def test_project_information(self):

        self.assertEqual(
            config.PROJECT_NAME,
            "Cloud Security Simulation"
        )

        self.assertEqual(
            config.PROJECT_VERSION,
            "1.0.0"
        )

    def test_project_directory_exists(self):

        self.assertTrue(config.BASE_DIR.exists())

        self.assertTrue(config.BASE_DIR.is_dir())

    def test_required_directories_exist(self):

        for directory in config.REQUIRED_DIRECTORIES:

            with self.subTest(directory=directory):

                self.assertTrue(directory.exists())
                self.assertTrue(directory.is_dir())

    def test_database_path(self):

        self.assertEqual(
            config.DATABASE_PATH.name,
            "cloud_security.db"
        )

        self.assertEqual(
            config.DATABASE_PATH.parent,
            config.DATABASE_FOLDER
        )

    def test_file_upload_limit(self):

        self.assertEqual(
            config.MAX_CONTENT_LENGTH,
            16 * 1024 * 1024
        )

    def test_allowed_file_extensions(self):

        expected_extensions = {
            "txt", "pdf", "jpg", "jpeg",
            "png", "csv", "docx"
        }

        self.assertEqual(
            config.ALLOWED_EXTENSIONS,
            expected_extensions
        )

    def test_encryption_configuration(self):

        self.assertEqual(
            config.ENCRYPTION_ALGORITHM,
            "Fernet"
        )

        self.assertEqual(
            config.ENCRYPTION_KEY_SIZE,
            32
        )

        self.assertEqual(
            config.HASH_ALGORITHM,
            "SHA256"
        )

    def test_flask_configuration(self):

        self.assertEqual(config.HOST, "127.0.0.1")
        self.assertEqual(config.PORT, 5000)

        self.assertEqual(
            config.Config.PROJECT_NAME,
            config.PROJECT_NAME
        )


if __name__ == "__main__":

    print("\nRunning Configuration Tests...\n")

    unittest.main(verbosity=2)
