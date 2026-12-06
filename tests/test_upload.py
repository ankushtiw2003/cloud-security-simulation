
import unittest
import io
from pathlib import Path

from app import app


class TestFileUpload(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

        self.upload_folder = (
            Path(__file__).resolve().parent.parent / "uploads"
        )

        self.upload_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        self.test_file_path = (
            self.upload_folder / "test_upload.txt"
        )

    def tearDown(self):
        if self.test_file_path.exists():
            self.test_file_path.unlink()

    def test_upload_page(self):
        response = self.client.get("/upload")

        self.assertIn(response.status_code, [200, 405])

    def test_valid_file_upload(self):
        response = self.client.post(
            "/upload",
            data={
                "file": (
                    io.BytesIO(b"Cloud security test data"),
                    "test_upload.txt"
                )
            },
            content_type="multipart/form-data"
        )

        self.assertIn(response.status_code, [200, 302])
        self.assertTrue(self.test_file_path.exists())

    def test_uploaded_file_content(self):
        self.client.post(
            "/upload",
            data={
                "file": (
                    io.BytesIO(b"Testing file upload"),
                    "test_upload.txt"
                )
            },
            content_type="multipart/form-data"
        )

        self.assertTrue(self.test_file_path.exists())

        with open(self.test_file_path, "rb") as file:
            content = file.read()

        self.assertEqual(content, b"Testing file upload")


if __name__ == "__main__":
    print("\nRunning File Upload Tests...\n")
    unittest.main(verbosity=2)
