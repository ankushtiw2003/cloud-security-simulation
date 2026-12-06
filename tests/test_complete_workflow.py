
import unittest

from app import app, UPLOAD_FOLDER


class TestCompleteWorkflow(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

        self.filename = "workflow_test.txt"
        self.file_path = UPLOAD_FOLDER / self.filename

    def tearDown(self):
        if self.file_path.exists():
            self.file_path.unlink()

    def test_complete_upload_download_workflow(self):

        # Step 1: Upload a file
        upload_response = self.client.post(
            "/upload",
            data={
                "file": (
                    __import__("io").BytesIO(
                        b"Complete Cloud Security Workflow Test"
                    ),
                    self.filename
                )
            },
            content_type="multipart/form-data"
        )

        self.assertEqual(upload_response.status_code, 200)
        self.assertTrue(self.file_path.exists())

        # Step 2: Download the uploaded file
        download_response = self.client.get(
            f"/download/{self.filename}"
        )

        self.assertEqual(download_response.status_code, 200)

        # Step 3: Verify downloaded content
        self.assertEqual(
            download_response.data,
            b"Complete Cloud Security Workflow Test"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
