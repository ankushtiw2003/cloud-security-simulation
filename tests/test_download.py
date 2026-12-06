
import unittest

from pathlib import Path

from app import app, UPLOAD_FOLDER


class TestFileDownload(unittest.TestCase):

    def setUp(self):

        app.config["TESTING"] = True

        self.client = app.test_client()

        self.test_filename = "download_test.txt"

        self.test_file_path = (
            UPLOAD_FOLDER / self.test_filename
        )

        with open(self.test_file_path, "wb") as file:
            file.write(b"Cloud Security Download Test")

    def tearDown(self):

        if self.test_file_path.exists():
            self.test_file_path.unlink()

    def test_successful_download(self):

        response = self.client.get(
            f"/download/{self.test_filename}"
        )

        self.assertEqual(response.status_code, 200)

    def test_downloaded_file_content(self):

        response = self.client.get(
            f"/download/{self.test_filename}"
        )

        self.assertEqual(
            response.data,
            b"Cloud Security Download Test"
        )

    def test_missing_file_download(self):

        response = self.client.get(
            "/download/non_existing_file.txt"
        )

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":

    print("\nRunning File Download Tests...\n")

    unittest.main(verbosity=2)
